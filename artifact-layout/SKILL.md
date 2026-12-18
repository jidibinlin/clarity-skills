---
name: artifact-layout
description: Reference for Clarity's private artifact workspaces, file responsibilities and local Git history.
---

# Artifact Layout

## Private workspace

Use `<project-root>/.scratch/<work-slug>/` for one effort. Use the host repository root for Git projects. Reuse existing workspaces and link canonical documents. Installed skill directories are not output locations.

Each work folder has its own local Git history with no remote. Keep artifacts out of host commits. Do not change global Git settings or publish or clean up private artifacts without permission. Git exclusion does not protect against other upload or packaging tools.

If `.scratch/<work-slug>/.git` does not exist, read [workspace-init.md](workspace-init.md) before writing.

### Check workspace ownership and status

- Run Git in the work folder without overrides for the repository, worktree or index. Require real directories for the folder and its `.git`, with no `.git/commondir`. Stop if `git rev-parse --show-toplevel` does not return the exact work folder or `git remote` lists a remote. Never fall back to the host.
- Read status without updating the index: `git --no-optional-locks status --porcelain -uall --ignored`.

## Record a confirmed write

- Check workspace ownership and status. On a Git host, check that it still ignores the work folder and tracks no `.scratch/` paths. If not, report the problem and any tracked paths. Stop without untracking anything.
- If a target has staged, unstaged or untracked changes, including ignored files, ask the human how to handle them before writing. Note unrelated changes without blocking the write.
- Write only the confirmed content. Record one commit for the confirmation, using only the exact workspace-relative files this writer changed. Include deletions and both names in a rename.
- Check ownership before staging or committing, including retries. Start each scoped command with `git --literal-pathspecs` so filenames are not patterns. Omit paths absent from `HEAD`, the index and the worktree. If none remain, report no change and stop.

1. If any paths remain in the index or worktree, stage those with `add -f -A -- <paths-to-stage>`. Keep already-staged deletions in the comparison and commit.
2. Run `diff --cached --quiet -- <confirmed-paths>`. Exit status 1 means there are changes. If Git returns 0, report that nothing changed and do not commit. Any other status is a failure.
3. Run `-c core.hooksPath=/dev/null commit --no-gpg-sign --only -m "<stage>: <change topic>" -- <confirmed-paths>`. Use the identity options below if needed. Keep the change history in commits, not in the specifications.

- On a lock conflict, retry the failed step at most twice with a short pause. Check whether a failed commit recorded this write before retrying. Never remove locks.
- If preparation or recording fails, report why and stop. Keep unwritten content in conversation and written files intact. Say explicitly if files were written but not committed.
- Append corrections as new commits. Do not amend, reset or rewrite history. Restore earlier content only at the human's explicit request.

### Commit identity

Check `git config --get user.name` and `git config --get user.email`. For each unset or empty value, add its option before `commit`: `-c user.name=Clarity` or `-c user.email=clarity@example.invalid`. Keep configured values. These options do not change Git configuration.

## Inspect versions during review

- Review read-only. Do not initialize Git, write, stage, commit or clean up files.
- If there is no workspace `.git`, use the full model and confirmation evidence. Note that no Git diff was available, but do not block `Pass` for that reason alone.
- Otherwise, check workspace ownership, read status and verify that the model files in scope are committed and match the supplied commit. Name uncommitted or mismatched model files and return `Changes required` or `Blocked`. Note unrelated changes without blocking `Pass`.
- Compare revisions with `git --no-pager diff --no-ext-diff --no-textconv <previous> <current>`. If the first review predates version control, use the migration baseline only if it matches the version reviewed. Otherwise, note that no earlier revision is comparable and reassess the full model.

## Directory structure

Create only what the chosen route needs.

```text
.scratch/<work-slug>/
├── issue.md
├── requirements.md
├── architecture.md
├── technical.md
├── technical/
│   └── <group>.md
└── assets/
    └── <name>.svg | <name>.html
```

A later change uses its own work folder and links the affected specifications.

A technical scope may use linked `technical/<group>.md` parts when it spans multiple groups or needs separate writing responsibility. These and the coordinating `technical.md` form one canonical model; parts are named by design scope, not agent identity.

## File responsibilities

| File | Responsibility |
| --- | --- |
| `issue.md` | Work definition and navigation: objective, scope, checkout, route and source links. Holds the Design Alignment Roadmap when present. |
| Model files | Current integrated specifications, with rationale beside the decisions it explains. |
| `assets/` | Optional confirmed visual attachments (`.svg` diagrams or self-contained `.html` previews) linked from model files; never a substitute for canonical Markdown specifications. |

Assign one writer per file at a time; other participants return proposals or reports to that writer. Use relative artifact links and repository-relative code paths, naming other checkouts explicitly.

Keep models clean. Do not add progress diaries to `issue.md`, separate state files, candidate drafts or duplicate approval registries. Preserve existing historical artifacts when reorganizing private workspaces.
