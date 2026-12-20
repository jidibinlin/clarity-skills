---
name: implement
description: Complete one approved implementation unit, including verification and independent review; continue its existing implementation or repair when present.
---

# Implement

```mermaid
flowchart TD
    Implement["Implement with TDD"] --> Verify["Verify implementation"]
    Verify --> Commit["Commit task changes"]
    Commit --> Delegate["Use code-review in current context<br/>Skill dispatches independent reviewers"]
    Delegate --> Spec["Spec review"]
    Delegate --> Standards["Standards review"]
    Spec --> Reports["Separate reports"]
    Standards --> Reports
    Reports --> Filter["Triage reports (review-triage)<br/>resolve noise with reviewers"]
    Filter -->|"Evidence dialogue<br/>(no code change)"| Resubmit["Send round updates or evidence<br/>to original reviewers"]
    Filter --> Filtered["Filtered report"]
    Filtered -->|"Verified fixes"| Fix["Fix implementation"]
    Fix --> Reverify["Verify fixes"]
    Reverify --> FixCommit["Commit this round's changes"]
    FixCommit --> Resubmit
    Resubmit --> Spec
    Resubmit --> Standards
    Filtered -->|"Stalled or requires<br/>spec/contract decision"| Escalate["Escalate to human<br/>with both sides' evidence"]
    Filtered -->|"No findings remain<br/>(both axes Pass)"| Return["Return result"]
```

Read the assigned requirements, design and relevant code.

Use the registered `tdd` skill in the current context to implement the work.
Follow repository conventions.
Complete affected callers, tests and documentation.

Apply engineering judgment within the intended behavior and design.
Resolve ordinary implementation details independently.
Discuss consequential changes to behavior, contracts or architecture.

Run relevant project checks and the full test suite.
Exercise the actual changed behavior.
Report actual results and material limits.

Complete implementation and verification.
Commit only this task's changes before the first review.

Use the `code-review` skill in the current context.
When review reports return, read and follow the registered `review-triage` skill to verify findings, resolve false positives or over-defensive blocking claims directly with the original reviewers, and produce a filtered report of genuinely useful items.

Act on the filtered report:
- For verified fixes, update the code, verify the fixes and commit only this round's changes.
- Send any new commit, verification evidence or rebuttals back to the original reviewers through their supported conversation channels.
- Escalate to the human only when dialogue with the reviewer stalls without new evidence, or when resolving an issue requires changing behavior, contracts or architecture.

Repeat until both axes `Pass` with no remaining findings.
Return the completed result to the caller.
