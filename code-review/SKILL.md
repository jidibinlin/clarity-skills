---
name: code-review
description: Review changes against requirements, technical design and repository standards through independent Spec and Standards subagents. Return both reports separately with their reviewer references.
---

# Code Review

Two-axis review of the supplied changes:

- **Standards:** Does the code follow repository standards and sound engineering practices?
- **Spec:** Does the code correctly implement the requirements and technical design?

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

Find the governing sources in this order:

1. Approved requirements, technical design and subsequent confirmed changes supplied by the caller.
2. Governing documents referenced by the task or commits.
3. Relevant requirements/design documents in the repository.

When a technical design is split across a macro file and linked group files (such as `technical.md` and `technical/<group>.md`), include the linked parts relevant to the reviewed change.

If the sources cannot be located, ask the caller where they are.
Do not invent requirements or substitute an unconfirmed proposal.

If no Spec basis exists, skip the Spec subagent and report
"Cannot assess — no Spec basis available", not Pass.

### 3. Identify the Standards sources

Locate the repository's documented coding standards, such as
CODING_STANDARDS.md, CONTRIBUTING.md and applicable project instructions,
plus the registered `tdd` skill's `TESTING.md` reference.

The Standards reviewer also applies the Fowler code-smell baseline from its prompt, even when the repository documents no standards.

### 4. Dispatch both review subagents in parallel

Give both reviewers the same change range and commit list. Pass the file references below so each subagent reads its own prompt and standards directly; the caller does not need to read them.

**Standards subagent inputs:**

- Prompt reference: [standards-reviewer-prompt.md](standards-reviewer-prompt.md) (read by the Standards subagent).
- The full diff command and commit list.
- Applicable repository standards file paths.
- `TESTING.md` reference from registered `tdd` (read by the Standards subagent).

**Spec subagent inputs:**

- Prompt reference: [spec-reviewer-prompt.md](spec-reviewer-prompt.md) (read by the Spec subagent).
- The full diff command and commit list.
- Governing requirements and technical-design paths or contents, including linked split parts (such as `technical/<group>.md`) relevant to the reviewed change.
- Subsequent confirmed changes that affect this review.

Reviewers inspect and report; they do not change the implementation.

### 5. Return the reports

Present the reports under separate ## Standards and ## Spec headings.
Return each reviewer's full report verbatim—do not compress findings into a terse summary, omit details, or merge, soften or rerank findings across axes.

Return the corresponding reviewer references with the reports.
If an axis was skipped, state why; do not represent it as passed.

The caller owns subsequent actions. If a report is overly compressed or unclear, ask its original reviewer to clarify or expand it rather than filling in missing context yourself.

## Why two axes

A change can pass one axis and fail the other:

- Code follows every standard but implements the wrong thing:
  Standards pass, Spec fail.
- Code implements the requested behavior but violates project standards:
  Spec pass, Standards fail.

Separate reports prevent one axis from masking the other.
