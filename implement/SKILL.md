---
name: implement
description: Complete one approved implementation unit, including verification and independent review; continue its existing implementation or repair when present.
---

# Implement

```mermaid
flowchart TD
    Implement["Implement with TDD"]:::work --> Verify["Verify implementation"]:::work
    Verify --> Commit["Commit task changes"]:::work
    Commit --> Review["Code review (code-review)<br/>dispatches independent reviewers"]:::review
    Review --> Reports["Separate review reports"]:::review
    Reports --> Filter["Triage reports (review-triage)<br/>resolve noise with reviewers"]:::work
    Filter -->|"Evidence dialogue<br/>(no code change)"| Resubmit["Continue original reviewers<br/>(round updates or evidence)"]:::reuse
    Filter --> Filtered["Filtered report"]:::work
    Filtered -->|"Verified fixes"| Fix["Fix implementation"]:::work
    Fix --> Reverify["Verify fixes"]:::work
    Reverify --> FixCommit["Commit this round's changes"]:::work
    FixCommit --> Resubmit
    Resubmit --> Reports
    Filtered -->|"Stalled or requires<br/>spec/contract decision"| Escalate["Escalate to human<br/>with both sides' evidence"]:::human
    Filtered -->|"No findings remain<br/>(all review axes Pass)"| Return["Return result"]:::done

    classDef work fill:#f3f4f6,stroke:#6b7280,color:#1f2937
    classDef review fill:#ede9fe,stroke:#6d28d9,color:#2e1065
    classDef reuse fill:#fef3e2,stroke:#c27803,color:#4a2b00
    classDef human fill:#dbeafe,stroke:#1d4ed8,color:#1e3a8a
    classDef done fill:#e6f4ea,stroke:#3b7a57,color:#183a27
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

Use the registered `code-review` skill in the current context.
When review reports return, read and follow the registered `review-triage` skill to verify findings, resolve false positives or over-defensive blocking claims directly with the original reviewers, and produce a filtered report of genuinely useful items.

Act on the filtered report:
- For verified fixes, update the code, verify the fixes and commit only this round's changes.
- Send any new commit, verification evidence or rebuttals back to the original reviewers through their supported conversation channels.
- Escalate to the human only when dialogue with the reviewer stalls without new evidence, or when resolving an issue requires changing behavior, contracts or architecture.

Repeat until all review axes `Pass` with no remaining findings.
Return the completed result to the caller.
