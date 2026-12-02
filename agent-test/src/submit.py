"""Host-side run command. After positive acknowledgement nothing here owns the run."""

import argparse
import json
import math
import os
import shutil
import signal
import stat
import subprocess
import sys
import threading
import tomllib
import uuid
from pathlib import Path

from materials import (
    ANTIGRAVITY_ACP_PROVIDER,
    SubmissionError,
    command,
    nix_environment,
    prepare,
    selected_worktree,
)

DEFAULT_TIMERS = {
    "discovery": 120,
    "poll": 60,
    "heartbeat": 600,
    "total": 3600,
    "grace": 30,
}


def host_config():
    root = os.environ.get("XDG_CONFIG_HOME")
    return (Path(root) if root else Path.home() / ".config") / "agent-test"


def config_section(filename, section, *, secret=False):
    path = host_config() / filename
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK)
    except FileNotFoundError:
        return {}
    except OSError as error:
        raise SubmissionError(f"cannot open host {filename}") from error
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):
            raise SubmissionError(f"host {filename} must be a regular file")
        if secret and (info.st_uid != os.geteuid() or info.st_mode & 0o077):
            raise SubmissionError(
                f"host {filename} must be owned by this user and private (chmod 600)"
            )
        try:
            value = tomllib.load(stream).get(section, {})
        except (tomllib.TOMLDecodeError, UnicodeError) as error:
            raise SubmissionError(f"invalid TOML in host {filename}") from error
        if not isinstance(value, dict):
            raise SubmissionError(f"host {filename} must use a [{section}] table")
        return value


def timers():
    overrides = config_section("settings.toml", "timers")
    if overrides.keys() - DEFAULT_TIMERS.keys():
        raise SubmissionError("unknown [timers] setting")
    for name, value in overrides.items():
        if type(value) not in (float, int) or value <= 0 or not math.isfinite(value):
            raise SubmissionError(
                f"timers.{name} must be a positive, finite number of seconds"
            )
    return DEFAULT_TIMERS | overrides


def omp_call(omp, *args):
    # Never evaluate a submitted project's .env or models.yml as *host* auth.
    # Neither output stream is a user diagnostic: either may contain a secret.
    try:
        return subprocess.run(
            [omp, *args],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            check=False,
            cwd=Path.home(),
            env={**os.environ, "NO_COLOR": "1", "FORCE_COLOR": "0"},
        )
    except OSError as error:
        raise SubmissionError("could not execute host OMP") from error


def host_token(omp, provider):
    result = omp_call(omp, "token", provider, "--raw")
    if result.returncode == 0:
        try:
            token = result.stdout.decode().rstrip("\r\n")
        except UnicodeError:
            token = ""
        if not token or any(ch in token for ch in "\x00\r\n"):
            raise SubmissionError("host OMP returned no usable credential")
        return token
    # OMP 19's token command gives the same exit code for an absent key and a
    # login/refresh error. Only its explicit absence diagnostic permits fallback.
    lines = result.stderr.decode(errors="replace").strip().splitlines()
    absent = f'No active credential found for provider "{provider}".'
    if result.returncode != 1 or not lines or lines[0] != absent or len(lines) > 2:
        raise SubmissionError("host OMP could not obtain credential; check login")
    if len(lines) == 2:
        prefix = "Configured providers: "
        if not lines[1].startswith(prefix) or provider.lower() in lines[1][
            len(prefix) :
        ].lower().split(", "):
            raise SubmissionError(
                "configured host OMP credential is unavailable; check login"
            )
    # Invalid grants can be disabled by OMP during refresh, disappearing from
    # token's active list. usage keeps those actionable tombstones distinct
    # from deliberate deletions; never use a second key after a bad login.
    status = omp_call(
        omp, "usage", "--provider", provider, "--json", "--no-extensions", "--redact"
    )
    try:
        summary = json.loads(status.stdout)
        known = [
            summary[field]
            for field in ("disabledCredentials", "accountsWithoutUsage", "reports")
        ]
        if status.returncode or not all(isinstance(rows, list) for rows in known):
            raise ValueError()
    except (ValueError, TypeError, KeyError):
        raise SubmissionError("cannot determine host OMP credential status") from None
    if any(known):
        raise SubmissionError(
            "configured host OMP credential is unavailable; check login"
        )
    return None


def host_antigravity_acp_assets():
    configured = os.environ.get("PI_CODING_AGENT_DIR", "").strip()
    if configured:
        agent_dir = Path(configured).expanduser()
    else:
        agent_dir = Path.home() / (os.environ.get("PI_CONFIG_DIR") or ".omp") / "agent"
    ext_candidate = agent_dir / "extensions" / ANTIGRAVITY_ACP_PROVIDER
    try:
        ext_dir = ext_candidate.resolve(strict=True)
    except OSError as error:
        raise SubmissionError(
            "host OMP is missing the antigravity-acp-provider extension"
        ) from error
    if not ext_dir.is_dir():
        raise SubmissionError(
            "host antigravity-acp-provider extension path is not a directory"
        )

    gemini_home = os.environ.get("GEMINI_HOME", "").strip()
    gemini_base = Path(gemini_home).expanduser() if gemini_home else Path.home() / ".gemini"
    acp_dir = gemini_base / "antigravity-acp"
    token_path = None
    for filename in ("antigravity-oauth-token", "acp_token.json"):
        candidate = acp_dir / filename
        if not candidate.is_file():
            continue
        try:
            stored = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, ValueError):
            continue
        if not isinstance(stored, dict):
            continue
        if filename == "antigravity-oauth-token":
            inner = stored.get("token")
            refresh = inner.get("refresh_token") if isinstance(inner, dict) else None
        else:
            refresh = stored.get("refresh_token")
        if isinstance(refresh, str) and refresh.strip():
            token_path = candidate
            break
    if token_path is None:
        raise SubmissionError(
            "no usable Antigravity ACP OAuth credential in host ~/.gemini/antigravity-acp"
        )

    state_dir = agent_dir / ANTIGRAVITY_ACP_PROVIDER
    config_path = state_dir / "config.json"
    models_cache_path = state_dir / "models-cache.json"
    return {
        "ext_dir": ext_dir,
        "token_path": token_path,
        "config_path": config_path.resolve() if config_path.is_file() else None,
        "models_cache_path": models_cache_path.resolve() if models_cache_path.is_file() else None,
    }


def stage_antigravity_acp(run, role_name, assets):
    agent_dir = run / "home/.omp/profiles" / role_name / "agent"
    ext_dest = agent_dir / "extensions" / ANTIGRAVITY_ACP_PROVIDER
    ext_dest.parent.mkdir(parents=True, exist_ok=True)
    if not ext_dest.exists() and not ext_dest.is_symlink():
        ext_dest.symlink_to(assets["ext_dir"])

    state_dest = agent_dir / ANTIGRAVITY_ACP_PROVIDER
    state_dest.mkdir(parents=True, exist_ok=True)
    if assets["config_path"] is not None:
        shutil.copyfile(assets["config_path"], state_dest / "config.json")
    if assets["models_cache_path"] is not None:
        shutil.copyfile(assets["models_cache_path"], state_dest / "models-cache.json")

    acp_dest = run / "home/.gemini/antigravity-acp"
    acp_dest.mkdir(parents=True, mode=0o700, exist_ok=True)
    token_dest = acp_dest / assets["token_path"].name
    if not token_dest.exists():
        fd = os.open(token_dest, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            with os.fdopen(fd, "wb") as dst, assets["token_path"].open("rb") as src:
                shutil.copyfileobj(src, dst)
        except BaseException:
            token_dest.unlink(missing_ok=True)
            raise


def role_payload(roles, run):
    omp = shutil.which("omp")
    cache = {}
    fallback = None
    acp_assets = None
    result = {}
    try:
        for name, role in roles.items():
            env = {}
            for provider, (model, variables) in role.providers.items():
                if provider == ANTIGRAVITY_ACP_PROVIDER and not variables:
                    try:
                        if acp_assets is None:
                            acp_assets = host_antigravity_acp_assets()
                        stage_antigravity_acp(run, name, acp_assets)
                    except SubmissionError as error:
                        raise SubmissionError(f"{name} {model}: {error}") from None
                    env["AGY_ACP_FORCE_FILE_STORAGE"] = "1"
                    continue
                if provider not in cache:
                    try:
                        token = host_token(omp, provider) if omp else None
                        if token is None:
                            if fallback is None:
                                fallback = config_section(
                                    "credentials.toml", "providers", secret=True
                                )
                            token = fallback.get(provider)
                            if (
                                not isinstance(token, str)
                                or not token.strip()
                                or any(c in token for c in "\x00\r\n")
                            ):
                                raise SubmissionError(
                                    "no provider credential in host OMP or credentials.toml"
                                )
                        cache[provider] = token
                    except SubmissionError as error:
                        raise SubmissionError(f"{name} {model}: {error}") from None
                env.update(dict.fromkeys(variables, cache[provider]))
            result[name] = {"model": role.model, "env": env}
        return result
    finally:
        cache.clear()
        if fallback is not None:
            fallback.clear()

def shell_derivation(tree):
    system = json.loads(
        command(
            ["nix-instantiate", "--eval", "--json", "--expr", "builtins.currentSystem"],
            "cannot determine local Nix system",
        )
    )
    # nix develop with an explicit #default tries the devShell before packages,
    # legacyPackages and a literal flake output. Resolve that same installable.
    for prefix in [
        f"devShells.{system}.",
        f"packages.{system}.",
        f"legacyPackages.{system}.",
        "",
    ]:
        try:
            drv = (
                command(
                    ["nix", "eval", "--raw", f"{tree}#{prefix}default.drvPath"],
                    "cannot resolve development environment",
                )
                .decode()
                .strip()
            )
        except SubmissionError:
            continue
        if drv.startswith("/") and drv.endswith(".drv"):
            return drv
    raise SubmissionError(
        "cannot resolve default Nix development environment derivation"
    )


def stop_unaccepted(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.wait()


def handoff(run, tree, payload):
    supervise = Path(__file__).resolve().with_name("supervise")
    request = json.dumps(payload, separators=(",", ":")).encode() + b"\n"
    payload.pop("roles").clear()
    process = subprocess.Popen(
        [
            "nix",
            "develop",
            "--ignore-env",
            f"{tree}#default",
            "--command",
            supervise,
            run,
        ],
        cwd=run,
        env=nix_environment(),
        start_new_session=True,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    expected = {"runId": run.name, "status": "submitted"}
    sent = False

    def send(data):
        nonlocal sent
        try:
            with process.stdin:
                process.stdin.write(data)
            sent = True
        except OSError:
            pass

    # Drain stdout concurrently: even before exec, a devShell can print its
    # own banner. Never copy that output into a log or the public JSON reply.
    writer = threading.Thread(target=send, args=(request,))
    del request
    accepted = False
    try:
        writer.start()
        with process.stdout:
            for line in iter(lambda: process.stdout.readline(65536), b""):
                try:
                    ack = json.loads(line)
                except (ValueError, UnicodeError):
                    continue
                if ack == expected:
                    # A shellHook can print arbitrary banners on this same
                    # stream. An acknowledgement is only meaningful once the
                    # receiver has persisted the actual source record.
                    try:
                        with (run / "run.log").open("rb") as log:
                            record = json.loads(log.readline())
                    except (FileNotFoundError, ValueError):
                        continue
                    if (
                        not isinstance(record, dict)
                        or record.get("event") != "submitted"
                        or any(
                            key not in record or record[key] != payload[key]
                            for key in ("source", "commit", "branch", "drv")
                        )
                    ):
                        continue
                    writer.join()
                    if sent:
                        accepted = True
                        return expected
                    break
        raise SubmissionError(
            "Nix environment or supervisor failed before acknowledgement"
        )
    finally:
        if not accepted:
            stop_unaccepted(process)
        if writer.ident is not None:
            writer.join()


def submit(args):
    project = Path(args.project).resolve()
    policy = timers()
    with selected_worktree(project, args.branch, args.commit) as (tree, commit):
        runs = Path.cwd() / "runs"
        runs.mkdir(mode=0o700, exist_ok=True)
        run = runs / str(uuid.uuid4())
        run.mkdir(mode=0o700)
        try:
            roles = prepare(tree, run)
            drv = shell_derivation(tree)
            return handoff(
                run,
                tree,
                {
                    "source": str(project),
                    "commit": commit,
                    "branch": args.branch,
                    "drv": drv,
                    "roles": role_payload(roles, run),
                    "policy": policy,
                    "observe": not args.no_observe,
                },
            )
        except BaseException:
            shutil.rmtree(run)
            raise


def main():
    parser = argparse.ArgumentParser(
        prog="run", description="Submit a committed agent test project or watch an accepted run."
    )
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("project", nargs="?", help="committed test project")
    action.add_argument("--watch", metavar="RUN_ID", help="stream view links and the final result")
    parser.add_argument("--branch")
    parser.add_argument("--commit")
    parser.add_argument("--no-observe", action="store_true", help="do not open OMP viewing rooms")
    args = parser.parse_args()
    if args.watch is not None:
        if args.branch is not None or args.commit is not None or args.no_observe:
            parser.error("--watch cannot be combined with submission options")
        from watch import watch

        return watch(args.watch)

    def interrupt(signum, frame):
        raise KeyboardInterrupt()

    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGHUP, interrupt)
    try:
        reply = submit(args)
    except SubmissionError as error:
        print(f"run: {error}", file=sys.stderr)
        return 1
    except (OSError, UnicodeError, ValueError, RuntimeError, OverflowError) as error:
        # Python/Nix/OMP error text may quote input data. Report only a safe
        # system diagnostic, never a command, parsed YAML/TOML, token or path.
        reason = (
            error.strerror if isinstance(error, OSError) else "invalid submission data"
        )
        print(f"run: submission failed: {reason}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("run: submission interrupted", file=sys.stderr)
        return 130
    print(json.dumps(reply, separators=(",", ":")), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
