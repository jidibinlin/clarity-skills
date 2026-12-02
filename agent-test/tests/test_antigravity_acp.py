import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SRC = Path(__file__).resolve().parents[1] / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import materials  # noqa: E402
import submit  # noqa: E402
import supervise  # noqa: E402


class AntigravityAcpSupportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def make_tree(self, role_cfg):
        tree = self.root / "tree"
        role_dir = tree / "roles/subject"
        role_dir.mkdir(parents=True)
        (role_dir / "config.yml").write_text(json.dumps(role_cfg), encoding="utf-8")
        return tree

    def test_prepare_role_does_not_shadow_extension_provider_in_models_yml(self):
        tree = self.make_tree(
            {
                "modelRoles": {
                    "default": "antigravity-acp-provider/gemini-4-neon",
                    "task": "antigravity-acp-provider/gemini-4-neon",
                },
                "defaultThinkingLevel": "medium",
            }
        )
        run = self.root / "run"
        run.mkdir()
        role = materials.prepare_role(tree, run, "subject", {"ompConfigDir": "roles/subject"})
        self.assertEqual(role.model, "antigravity-acp-provider/gemini-4-neon")
        self.assertEqual(
            role.providers,
            {"antigravity-acp-provider": ("antigravity-acp-provider/gemini-4-neon", set())},
        )
        agent_dir = run / "home/.omp/profiles/subject/agent"
        self.assertTrue((agent_dir / "config.yml").is_file())
        self.assertFalse((agent_dir / "models.yml").exists())

    def test_role_payload_stages_extension_state_and_private_token(self):
        host_omp = self.root / "host-omp"
        ext_src = host_omp / "extensions/antigravity-acp-provider"
        ext_src.mkdir(parents=True)
        state_src = host_omp / "antigravity-acp-provider"
        state_src.mkdir(parents=True)
        (state_src / "config.json").write_text('{"runtimeSource":"cli"}\n', encoding="utf-8")
        (state_src / "models-cache.json").write_text('{"models":[]}\n', encoding="utf-8")

        gemini_home = self.root / "host-gemini"
        acp_src = gemini_home / "antigravity-acp"
        acp_src.mkdir(parents=True)
        (acp_src / "antigravity-oauth-token").write_text(
            json.dumps({"token": {"refresh_token": "secret-refresh-token"}}),
            encoding="utf-8",
        )

        tree = self.make_tree(
            {"modelRoles": {"default": "antigravity-acp-provider/gemini-4-neon"}}
        )
        run = self.root / "run"
        run.mkdir()
        role = materials.prepare_role(tree, run, "subject", {"ompConfigDir": "roles/subject"})

        with mock.patch.dict(
            os.environ,
            {
                "PI_CODING_AGENT_DIR": str(host_omp),
                "GEMINI_HOME": str(gemini_home),
            },
            clear=False,
        ):
            payload = submit.role_payload({"subject": role}, run)

        self.assertEqual(
            payload["subject"],
            {
                "model": "antigravity-acp-provider/gemini-4-neon",
                "env": {"AGY_ACP_FORCE_FILE_STORAGE": "1"},
            },
        )
        agent_dir = run / "home/.omp/profiles/subject/agent"
        ext_link = agent_dir / "extensions/antigravity-acp-provider"
        self.assertTrue(ext_link.is_symlink())
        self.assertEqual(ext_link.resolve(), ext_src.resolve())
        self.assertEqual(
            (agent_dir / "antigravity-acp-provider/config.json").read_text(encoding="utf-8"),
            '{"runtimeSource":"cli"}\n',
        )
        self.assertEqual(
            (agent_dir / "antigravity-acp-provider/models-cache.json").read_text(encoding="utf-8"),
            '{"models":[]}\n',
        )
        staged_token = run / "home/.gemini/antigravity-acp/antigravity-oauth-token"
        self.assertTrue(staged_token.is_file())
        self.assertEqual(stat.S_IMODE(staged_token.stat().st_mode), 0o600)

    def test_missing_token_fails_submission_without_leaking_paths_or_secrets(self):
        host_omp = self.root / "host-omp"
        (host_omp / "extensions/antigravity-acp-provider").mkdir(parents=True)
        gemini_home = self.root / "host-gemini-empty"
        gemini_home.mkdir()

        tree = self.make_tree(
            {"modelRoles": {"default": "antigravity-acp-provider/gemini-4-neon"}}
        )
        run = self.root / "run"
        run.mkdir()
        role = materials.prepare_role(tree, run, "subject", {"ompConfigDir": "roles/subject"})

        with mock.patch.dict(
            os.environ,
            {
                "PI_CODING_AGENT_DIR": str(host_omp),
                "GEMINI_HOME": str(gemini_home),
            },
            clear=False,
        ):
            with self.assertRaises(materials.SubmissionError) as ctx:
                submit.role_payload({"subject": role}, run)
        self.assertIn("no usable Antigravity ACP OAuth credential", str(ctx.exception))

    def test_role_overlay_reads_default_thinking_level(self):
        run = self.root / "run"
        agent_dir = run / "home/.omp/profiles/subject/agent"
        agent_dir.mkdir(parents=True)
        (agent_dir / "config.yml").write_text(
            json.dumps(
                {
                    "modelRoles": {"default": "antigravity-acp-provider/gemini-4-neon"},
                    "defaultThinkingLevel": "medium",
                }
            ),
            encoding="utf-8",
        )
        supervisor = supervise.Supervisor(
            run,
            {
                "policy": {"poll": 5, "discovery": 10, "heartbeat": 60, "total": 120, "grace": 5},
                "roles": {
                    "subject": {"model": "antigravity-acp-provider/gemini-4-neon"},
                    "coordinator": {"model": "openai-codex/gpt-6.2-sol"},
                },
            },
            log=None,
            children_file=None,
        )
        overlay, thinking = supervisor.role_overlay("subject")
        self.assertTrue(overlay.is_file())
        self.assertEqual(thinking, "medium")


if __name__ == "__main__":
    unittest.main()
