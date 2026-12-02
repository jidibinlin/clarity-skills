---
name: tdd
description: Use for test-first features, bug fixes, and behavioral integration tests. Independent reviewers read this skill's TESTING.md directly.
---

# Test-Driven Development

Read [TESTING.md](TESTING.md) before constructing tests. Work in the current implementer context; behavior selection and coding belong to the same loop.

## Overview

Write the test first. Observe the intended failure. Implement the behavior.
Refactor while keeping tests green.

Work from the agreed design and apply engineering judgment.
Resolve ordinary gaps autonomously; discuss consequential design changes
with the human.

## When to Use

Use TDD for new features, bug fixes and behavior changes.

For refactoring:
- Assess whether new tests are needed.
- Keep, adapt, replace or remove existing tests based on their relevance.
- Preserve coverage of behavior that must remain unchanged.

When automated TDD is impractical, explain the limitation and exercise
the behavior through an appropriate direct scenario.

## Core Principle

Tests must verify intended behavior and contracts, not accommodate
the current implementation.

- Derive expected outcomes from requirements and contracts.
- Do not reproduce implementation logic to calculate expected results.
- Do not change expectations merely to make the current code pass.

## Red–Green–Refactor

```mermaid
flowchart TD
    Red["RED<br/>Write or reuse behavior test"] --> CheckRed{"Run test and inspect result"}
    CheckRed -->|"Failure exposes target behavior gap"| Green["GREEN<br/>Implement current behavior"]
    CheckRed -->|"Test or environment error"| Red
    CheckRed -->|"Target behavior already covered"| Next{"Check remaining scope"}
    Green --> CheckGreen{"Run test and relevant regressions<br/>Do they pass?"}
    CheckGreen -->|"Fail: diagnose against contract and fix"| Green
    CheckGreen -->|"Pass, cleanup needed"| Refactor["REFACTOR<br/>Clean up without changing behavior"]
    Refactor --> CheckGreen
    CheckGreen -->|"Pass, no cleanup needed"| Next
    Next -->|"More behaviors remain"| Red
    Next -->|"Scope complete"| Done["Complete current scope"]
```

### RED — Write a Behavior Test

Write or reuse a test that expresses the next behavior.

- Focus on one behavior through its public interface.
- Name the test after the expected behavior.
- Exercise real code; substitute dependencies only when necessary.
- Assert observable behavior (outcomes, state, side effects), not internal constants or mock presence.
- Multiple assertions are fine when they jointly establish one behavior.

### Verify RED — Understand the Result

Run the focused test with the project's test runner and inspect the result.

- Expected failure: confirm it exposes the intended behavior gap.
- Unexpected failure: diagnose the cause and correct test or environment errors.
- Pass: assess coverage. Keep a valid test; correct a test that misses
  the intended behavior.

Reuse applicable failure evidence instead of rerunning solely to confirm
an already observed failure.

### GREEN — Minimal Code

Write the simplest production code that implements the current behavior
and makes its test pass.

Do not add speculative features, options or unrelated changes; "minimal" means no unrequested expansion, not omitting required behavior.

### Verify GREEN — Check the Result

Run the behavior test and relevant regressions.

- Confirm both the behavior test and relevant regressions pass.
- Diagnose failures against the contract and fix regressions introduced
  by the change.
- Inspect errors and warnings; distinguish new problems from pre-existing ones.

Before completing the change, run the project's full test suite.
Report actual results and all observed unresolved failures.

### REFACTOR — Clean Up

After tests pass, make useful improvements:
- Remove duplication.
- Improve names.
- Extract helpers where they simplify the code.

Preserve behavior and rerun affected tests.
Do not add new behavior in this step.

Skip refactoring when there is nothing useful to improve.

### Repeat

Review the remaining scope and behavior coverage.
Choose the next behavior that needs implementation or verification.
Repeat until the assigned scope is complete.

## Good Tests

| Quality | Good | Bad |
| --- | --- | --- |
| Focused | One behavior, with the assertions needed to establish it | Unrelated behaviors bundled together |
| Clear | Name describes the expected behavior | Names such as `test1` or `works` |
| Shows intent | Demonstrates how the interface is used and what it guarantees | Obscures what the code should do |

Before finalizing any test:
- Name the production bug that should make it fail; avoid change detectors (constants, exact wording, private structure) and source-text greps.
- Derive expected values independently (hand-checked literals or fixtures), never by reusing the code under test.
- Test your code's boundary contract, not framework mechanics or trivial getters/forwarders without logic.
- Keep test-only helpers and cleanup out of production APIs.
- Run a quick mutation check: a wrong constant/argument, wrong branch, missing side effect, empty return or missing boundary validation should fail at least one test.

Read [writing-good-tests.md](writing-good-tests.md) before introducing mocks, fakes, spies or test-only helpers, or when test boundaries or setup become complex.

## When Stuck

| Problem | Suggestions |
| --- | --- |
| Unsure how to test | Start with the expected outcome and assertion, using the intended public interface. Clarify missing behavior when needed. |
| Test too complicated | Review the test boundary and setup; consider simplifying the interface. |
| Everything needs mocking | Check dependency boundaries and coupling; consider real collaborators or dependency injection. |
| Test setup too large | Reuse fixtures or extract test helpers. If setup remains complex, revisit the interface and dependencies. |
