# Initialize a private workspace

## Isolate the workspace from host Git

- If the project is not in a Git worktree, tell the human there is no host Git exclusion. Skip the host checks and do not initialize Git at the project root.
- Otherwise, run `git ls-files -- .scratch` from the host Git root. If it lists any paths, report them and stop. Do not untrack them.
- Resolve the host's local exclusion file with `git rev-parse --git-path info/exclude`. Add `/.scratch/` without removing existing entries. Verify it with `git check-ignore -q --no-index -- .scratch/<work-slug>/` and stop if verification fails.

## Initialize the work folder

- Use `.scratch/<work-slug>/` directly, not a symlink. One writer creates the folder and runs `git init --template=` from that exact location before other writers start.
- Apply the [workspace ownership check](SKILL.md#check-workspace-ownership-and-status) before staging or committing. Do not configure a remote or change global Git settings.

## Preserve an existing unversioned workspace

If the newly initialized folder already contains files, record them all before writing any confirmed changes:

1. Run `git add -f -A -- .` to include hidden and ignored files. If `git ls-files --stage` shows a Git link (mode `160000`) instead of an embedded repository's files, report it and stop before committing.
2. Run `git -c core.hooksPath=/dev/null commit --no-gpg-sign -m "Artifacts: preserve existing workspace"`. Use the [commit identity options](SKILL.md#commit-identity) if needed. This is the only time to stage the whole workspace.

If setup or the baseline commit fails, stop and report why. Preserve the existing files and finish an incomplete baseline before resuming writes. Never stage or commit in the host as a fallback.
