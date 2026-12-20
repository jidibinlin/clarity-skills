---
name: code-review
description: Review changes against the governing specification, code correctness and repository standards through independent Spec, Correctness and Standards subagents. Return all three reports separately with their reviewer references.
---

# Code Review

Three-axis review of the supplied changes:

- **Spec:** Does the code correctly implement the governing specification?
- **Correctness:** Is the implementation sound in practice—free of logic bugs, concurrency or failure-path hazards, resource leaks, unintended regressions, and weak or incomplete tests?
- **Standards:** Does the code follow repository standards and sound engineering practices?

Run the axes in parallel subagents so they form independent judgments.
Return their reports separately to the caller.

## Process

### 1. Pin the review range

Use the comparison point or commit range supplied by the caller.
Resolve ambiguous scope from the task and repository before asking the caller.

Capture the chosen diff command and commit list once.

For an explicit base/head range:

```bash
git diff <base>..<head>
git log <base>..<head> --oneline
```

For a fixed-point comparison against the merge-base:

```bash
git diff <fixed-point>...HEAD
git log <fixed-point>..HEAD --oneline
```

Confirm that the references resolve and the diff is non-empty before dispatching reviewers.
Report an invalid reference or empty scope before starting subagents.

### 2. Identify the Spec sources

Find the governing specification in this order:

1. Approved technical design and subsequent confirmed changes supplied by the caller (or referenced by the task or commits, or present in the repository).
2. Only when no technical design exists for the change: approved requirements or task specification and subsequent confirmed changes.

When a technical design is split across a macro file and linked group files (such as `technical.md` and `technical/<group>.md`), include the linked parts relevant to the reviewed change. When a technical design exists, pass only the technical design (and subsequent confirmed changes) as the Spec basis—do not also pass requirements documents.

If the sources cannot be located, ask the caller where they are.
Do not invent a specification or substitute an unconfirmed proposal.

- The **Spec** subagent uses that governing specification as its compliance basis. If no Spec basis exists, skip only the Spec subagent and report `"Cannot assess — no Spec basis available"`, not Pass.
- The **Correctness** subagent receives the relevant technical design and subsequent confirmed design changes when available (omit requirements documents) as intent and boundary context so deliberate design choices are not misflagged as bugs. When no technical design exists, the Correctness subagent still runs using the task context, commits and surrounding codebase.

### 3. Identify the Standards sources

Locate the repository's documented coding standards, such as `CODING_STANDARDS.md`, `CONTRIBUTING.md` and applicable project instructions.

The Standards reviewer also applies the Fowler code-smell baseline from its prompt, even when the repository documents no standards.

### 4. Dispatch all three review subagents in parallel

Give all active reviewers the same change range and commit list. Pass the file references below so each subagent reads its own prompt and standards directly; the caller does not need to read them.

**Spec subagent inputs:**

- Prompt reference: [spec-reviewer-prompt.md](spec-reviewer-prompt.md) (read by the Spec subagent).
- The full diff command and commit list.
- Governing specification paths or contents: the relevant technical design (including linked split parts such as `technical/<group>.md`), or—only when no technical design exists—the approved requirements or task specification.
- Subsequent confirmed changes that affect this review.

**Correctness subagent inputs:**

- Prompt reference: [correctness-reviewer-prompt.md](correctness-reviewer-prompt.md) (read by the Correctness subagent).
- The full diff command and commit list.
- Relevant technical-design paths or contents when available (including linked split parts such as `technical/<group>.md` and subsequent confirmed design changes; omit requirements documents).

**Standards subagent inputs:**

- Prompt reference: [standards-reviewer-prompt.md](standards-reviewer-prompt.md) (read by the Standards subagent).
- The full diff command and commit list.
- Applicable repository standards file paths.

Reviewers inspect and report; they do not change the implementation.

### 5. Return the reports

Present the reports under separate `## Spec`, `## Correctness` and `## Standards` headings.
Return each reviewer's full report verbatim—do not compress findings into a terse summary, omit details, or merge, soften or rerank findings across axes.

Return the corresponding reviewer references with the reports.
If an axis was skipped, state why; do not represent it as passed.

The caller owns subsequent actions. If a report is overly compressed or unclear, ask its original reviewer to clarify or expand it rather than filling in missing context yourself.

## Why three axes

A change can pass two axes and fail the third:

- Code is bug-free and clean but implements the wrong thing:
  Correctness and Standards pass, Spec fails.
- Code matches the spec and reads cleanly but has a race, leak, edge-case bug or hollow tests:
  Spec and Standards pass, Correctness fails.
- Code matches the spec and runs correctly but violates repository standards or introduces avoidable structural debt:
  Spec and Correctness pass, Standards fails.

Separate reports prevent one axis from masking the others.
