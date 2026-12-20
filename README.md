# Clarity Skills

Human-led requirements and technical design, followed by implementation against approved models. Skills provide goals, useful methods and key decision boundaries; the model chooses ordinary investigation and implementation details.

To exercise a skill with two independent OMP sessions, see the [isolated agent test runner](agent-test/README.md). It keeps the conversations and workspace for human analysis; it does not grade the skill.

## Workflows

| Skill | Outcome | Content standard |
| --- | --- | --- |
| [clarify-requirements](clarify-requirements/SKILL.md) | Requirements and domain behavior | [REQUIREMENTS-MODEL.md](clarify-requirements/REQUIREMENTS-MODEL.md) |
| [clarify-technical-design](clarify-technical-design/SKILL.md) | Concrete files, topology, flows, data and contracts | [TECHNICAL-MODEL.md](clarify-technical-design/TECHNICAL-MODEL.md) |
| [implement](implement/SKILL.md) | One bounded implementation unit | — |

Requirements → technical design → implementation. Stage approval does not automatically launch the next stage.

The original implementer uses `tdd` for initial behavior and behavioral repairs, then uses `code-review` in the current context to dispatch independent Spec and Standards reviewers. Repair rounds return directly to those same reviewers. Existing progress is continued when present, not required to start.

`clarify-technical-design` remains one skill for the leader, closed-loop designers and their scouts. Designers clarify and write their assigned local models with the human. The leader takes over affected model revisions during coordination and whole-model review. Shared definitions have one authoritative location, and the complete model may include linked parts with one active writer per file. Whole-model review and final human approval remain distinct from local confirmation.

`Roles and collaboration` separates local human–designer clarification from human–leader coordination. The human initiates cross-group coordination and progression. Assignments name the role and require reading the complete skill and its authoring standard. Loading or re-reading does not expand the assignment.

## Responsibilities and reading

- **SKILL.md:** the working method and key human/agent handoffs.
- **Content standard:** read before authoring; the same criteria guide generation and independent review. Cross-stage imports name applicable content sections; the consuming stage owns its method, role routing and approval route.
- **Subagent prompts:** scope independent reviewers, design proposers and factual scouts; passed as references for each subagent to read directly.
- [communication-style](rules/communication-style.md): session-wide rules for shared context, clear explanations, diagram-first habits and consequential questions.
- [diagramming](diagramming/SKILL.md): on-demand visual modeling reference (Mermaid by default, plus static SVG and self-contained HTML previews when needed) for view selection, semantic color encoding, visual hierarchy, readability and verification.
- [tdd](tdd/SKILL.md): the implementer's behavioral loop, including repair. [writing-good-tests.md](tdd/writing-good-tests.md) provides on-demand test-writing and mocking guidance, adapted from [Superpowers `bb92a77`](https://github.com/obra/superpowers/blob/bb92a77741419a4ab5f06e711a283343f1ada0c3/skills/test-driven-development/writing-good-tests.md) under its [MIT license](tdd/LICENSE.superpowers). [TESTING.md](tdd/TESTING.md) supplies shared test-quality criteria.
- [code-review](code-review/SKILL.md): Spec and Standards review criteria and independent subagent dispatch. Returns separate reports; `implement` owns evaluation, repairs, rebuttals and re-review with the same reviewers.
  Adapted from [Matt Pocock v1.3.1](https://github.com/mattpocock/skills/blob/v1.3.1/skills/engineering/code-review/SKILL.md) under its [MIT license](code-review/LICENSE.mattpocock).
- [review-triage](review-triage/SKILL.md): on-demand evaluation and filtering of review reports—resolving false positives or over-defensive claims with the reviewer and keeping only genuinely useful items.
- [parallel-design](parallel-design/SKILL.md): reusable peer-tier proposals run behind the scenes to mature designs before presenting them to the human.
- [editorial-check](editorial-check/SKILL.md): behind-the-scenes editorial check loop with a fresh general-purpose subagent against caller-supplied prompts and standards until `Clean`.
- [artifact-layout](artifact-layout/SKILL.md): private workspace layout, file responsibilities and local Git history.
- [collaboration-guidance](collaboration-guidance/SKILL.md): reusable factual scouts, scope and naming, preparation and consultation. Technical clarification owns its design coordination, writing and approval flow.

Keep guidance focused on this workflow's choices, not exhaustive policies or generic engineering instruction. Assess the complete reading path: moving restrictions into referenced files is not simplification.

Micro technical proposals and document drafts present concrete definitions with their operations and flows. Use target-language declarations for program types, native/dynamic schemas where appropriate, and precise references for unchanged definitions; prose explains rather than replaces them.

## Installation

Register complete skill directories and their dependencies in the agent harness. Stages use `artifact-layout` and `review-triage`; implementation also uses `tdd` and `code-review`. Code reviewers read `tdd`'s TESTING.md directly. Resolve cross-skill resources through their registered owner and companion files relative to the installed skill. Reading a reference does not start its owner's workflow.

Register [diagramming](diagramming/SKILL.md) alongside `communication-style` so sessions, `progressive-modeling`, requirements clarification, technical clarification and their independent reviewers can load it on demand. Requirements clarification, technical clarification, parallel design and code review use `progressive-modeling`. Register [brainstorming](brainstorming/SKILL.md) alongside it for optional exploration when a direction is unclear. Technical clarification also uses `collaboration-guidance` and `parallel-design`.

Ordinary directory copying is sufficient; no source symlinks or installation-manager-specific packaging is required. Installed skills need not be siblings. OMP supports `skill://<name>` and `skill://<name>/<resource>`; other harnesses use native discovery. Register `tdd` and `code-review` unambiguously alongside any upstream skills. Installing skill directories alone does not change global instructions.

### Choosing a designer session host

If the technical design leader assigns groups to other designers, register your own
`start-designer-session` skill in the leader's harness. Use [designer-session-integration](designer-session-integration/SKILL.md)
when writing or testing that implementation, not when assigning a group. Clarity does not
register a default launcher. No launcher is needed when the leader designs the group.

For OMP, install your implementation as `~/.omp/agent/skills/start-designer-session/SKILL.md`
on the leader's host (use the active profile's agent directory for a named profile).
Use `name: start-designer-session` and a `description` in the skill's frontmatter.
Alternatively, list the **parent of the skill directory** under `skills.customDirectories`
in the active agent directory's `config.yml`. Other harnesses can register the same skill
name through their native discovery. To change hosts, replace the selected implementation;
neither the design skill nor the project needs to change.

### Configuring parallel design proposers

[parallel-design](parallel-design/SKILL.md) dispatches peer-tier proposers from a user-managed configuration file at `${XDG_CONFIG_HOME:-$HOME/.config}/clarity-skills/parallel-design.yml`, keyed by harness so each harness uses its own native model or agent selectors:

```yaml
harnesses:
  omp:
    proposers:
      - id: neon
        model: antigravity-acp-provider/gemini-4-neon:high
      - id: astra
        model: openai-codex/gpt-6.3-astra:high
```

Each entry in `harnesses.<harness>.proposers` specifies an `id` plus at least one of `model` (per-call model selector) or `agent` (named subagent). Configure at least two peer-tier proposers comparable to the spec framer and reviewer; if the file or active harness section is missing, `parallel-design` stops and reports the missing configuration rather than silently downgrading to lower-tier default workers.

For OMP, configure the active agent directory's `config.yml` to allow per-call proposer models, narrow `task.perCallModelAllow` to exact `provider/model-id` values (without thinking suffixes), and set `task.maxRecursionDepth: 2` if you want proposers to be able to spawn lightweight read-only scouts:

```yaml
task:
  perCallModel: "on"
  perCallModelAllow:
    - openai-codex/gpt-6.3-astra
    - antigravity-acp-provider/gemini-4-neon
  maxRecursionDepth: 2
```

### Communication rules

Install [rules/communication-style.md](rules/communication-style.md) as session-wide instructions, not a skill. OMP loads it through its native `alwaysApply` rules pipeline, OpenCode adds it through a JavaScript plugin, and Codex uses its global `AGENTS.md`. These rules do not select or start other Clarity workflows.

`rules/communication-style.md` is the single source. Building generates `plugins/dist/clarity-communication-style.md` (with `alwaysApply: true` frontmatter for OMP) and the standalone `plugins/dist/opencode.js` plugin; neither installed artifact reads the checkout or needs companion assets. Rebuild and reinstall when the rule changes. When migrating from older versions, remove `~/.omp/agent/extensions/clarity.js` and any old `communication-style` skill registration.

From the repository root, with Bun installed:

```sh
bun plugins/build.mjs
(cd plugins && bun run test)
install -Dm644 plugins/dist/clarity-communication-style.md ~/.agents/rules/clarity-communication-style.md
install -Dm644 plugins/dist/opencode.js ~/.config/opencode/plugins/clarity.js
```

Installing the OMP rule under `~/.agents/rules/` makes it apply across all OMP profiles automatically (a profile-local `<agent-dir>/rules/clarity-communication-style.md` or project `.omp/rules/clarity-communication-style.md` still overrides it by precedence). For a custom OpenCode configuration directory, install `opencode.js` into its active `plugins/` directory instead. Restart OpenCode after updating its plugin; OMP picks up rule changes on new sessions, `/clear`, `/new`, or `/reload-plugins`. Install only one copy per runner.

For Codex without Home Manager, merge the rule body into `$CODEX_HOME/AGENTS.md` (default `~/.codex/AGENTS.md`), preserving existing instructions. Do not replace the file or set `model_instructions_file`. If `AGENTS.override.md` exists there, Codex uses it instead; reconcile that file before relying on this installation. Project instructions remain separate.

#### Home Manager

Pass this repository's non-flake input as `clarity-skills` through `extraSpecialArgs`, then add to your home module:

```nix
{ clarity-skills, ... }:
{
  imports = [ "${clarity-skills}/plugins/home-manager.nix" ];
  programs.clarityPlugins.enable = true;
}
```

The option is disabled by default. Enabling it builds and tests the OMP rule and OpenCode plugin with Nix, installs them at `~/.agents/rules/clarity-communication-style.md` and `~/.config/opencode/plugins/clarity.js`, and appends the rule to Home Manager's `home.file.".codex/AGENTS.md".text` using `lib.mkAfter`. Other text definitions are retained; the module does not force-overwrite existing unmanaged files. Bring such files under Home Manager while preserving their content before activation.

Update the pinned repository input, apply your Home Manager configuration, and start new sessions. OMP discovers `~/.agents/rules/` across named profiles automatically; custom OpenCode directories and `CODEX_HOME` need the same rules installed in their active configuration locations. The package is also available through `pkgs.callPackage "${clarity-skills}/plugins" { }`.

In OMP, the native `alwaysApply` rule renders in the static system-prompt prefix (`<generic-rules>`), deduplicates natively, applies to both main and subagent sessions, and honors `--no-rules` and `ttsr.disabledRules`. In OpenCode, the plugin preserves existing system blocks and uses a build-time source fingerprint to prevent duplicate insertion across inherited or rebuilt contexts, even if whitespace is normalized; OpenCode's system-transform hook is experimental, so recheck compatibility when upgrading the runner.

## Private artifacts and decisions

Use the locally excluded `.scratch/<work-slug>/` layout. Each work folder keeps its own local Git history of confirmed writes, with no remote. See [artifact-layout](artifact-layout/SKILL.md) for how the history stays separate from the project. `issue.md` defines and links the work; models hold the current specification.

Show specification changes and obtain confirmation before writing them. Authorized implementation proceeds autonomously within the approved design. Preserve the original implementer/reviewer pair through repairs and obtain final human approval or acceptance for the stage result. These approvals do not authorize publication of private artifacts.
