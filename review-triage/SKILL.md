---
name: review-triage
description: Use when receiving an independent review report to verify blocking and optional findings, resolve false positives or over-defensive claims with the reviewer, and produce a filtered report of only genuinely useful items.
---

# Review Triage

Evaluate an independent review report and filter it down to what is genuinely useful.
The output is a **filtered report** for the consuming stage or human to act on—not a raw dump of every reviewer remark.

```mermaid
flowchart TD
    Raw["Independent review report<br/>(blocking + optional)"]:::input --> Verify["Verify every finding against<br/>code/model, invariants & specs"]:::step
    Verify -->|"Unclear"| Clarify["Ask original reviewer<br/>to clarify"]:::dialogue
    Clarify -.-> Verify

    Verify -->|"Optional noise<br/>(false / over-defensive / meaningless)"| Drop["Drop noise<br/>(exclude from report)"]:::drop
    Verify -->|"Blocking noise or<br/>inflated severity"| Dialogue["Share concrete evidence<br/>with original reviewer"]:::dialogue
    Dialogue -->|"Reviewer withdraws"| Drop
    Dialogue -->|"Reviewer surfaces<br/>valid new evidence"| KeepValid["Keep as verified finding"]:::keep
    Dialogue -.->|"Stalls with no new facts"| KeepEsc["Keep for human judgment<br/>(both sides' evidence)"]:::escalate

    Verify -->|"Valid defect or<br/>meaningful improvement"| KeepValid
    Verify -->|"Upstream spec/design gap<br/>or real tradeoff"| KeepEsc

    KeepValid --> Out["Filtered report<br/>(no findings remain if all noise removed)"]:::output
    KeepEsc --> Out

    classDef input fill:#ede9fe,stroke:#6d28d9,color:#2e1065
    classDef step fill:#e8eef7,stroke:#4a6fa5,color:#1a2b42
    classDef dialogue fill:#fef3e2,stroke:#c27803,color:#4a2b00
    classDef drop fill:#f3f4f6,stroke:#6b7280,color:#1f2937,stroke-dasharray: 4 3
    classDef keep fill:#e6f4ea,stroke:#3b7a57,color:#183a27
    classDef escalate fill:#fde8e8,stroke:#b91c1c,color:#450a0a
    classDef output fill:#dbeafe,stroke:#1d4ed8,color:#1e3a8a
```

## Verify every finding

Inspect cited locations, callers, upstream invariants, runtime or test facts and governing criteria directly for both `blocking` and `optional` findings.

Check the classification as well as the claim:
- A `blocking` item may be a false positive or a stylistic preference.
- An `optional` note may hide a real defect or a meaningful improvement.

Watch for common noise:
- **Misreads:** Wrong assumptions about call paths, lifetimes or invariants already enforced upstream.
- **Over-defensive demands:** Guards, fallbacks or abstractions for states impossible under the governing contract.
- **Legacy inertia:** Existing behavior used to contradict a confirmed target decision or compatibility stance.
- **Meaningless feedback:** Cosmetic nitpicks with no practical impact on behavior, clarity or maintainability, or suggestions whose complexity and churn clearly outweigh their benefit.
- **Inflated severity:** Unrequested scope or style preferences presented as blocking.

If a finding is unclear, ask the original reviewer to clarify through its supported conversation channel before judging it.

## Filter noise through verification and dialogue

- **Drop optional noise:** Discard optional notes that are factually wrong, over-defensive or meaningless. Do not carry dropped noise into the filtered report.
- **Resolve blocking disagreements with the original reviewer:** For a blocking finding that is a misread, over-defensive demand, contradiction with approved decisions, meaningless feedback or inflated severity, do not add defensive workarounds. Reply directly to the original reviewer through its supported conversation channel (do not dispatch a new reviewer) with concrete evidence (locations, invariants, spec citations or test/runtime facts) and work through the facts together: if the reviewer surfaces valid new evidence, adopt the fix; if your evidence holds, expect the reviewer to narrow or withdraw the finding.
- **Never drop blocking findings unilaterally:** A blocking item leaves the filtered report only after the original reviewer withdraws it upon checking the evidence.
- **Escalate only when human judgment is needed:** Keep a contested item in the filtered report only when evidence-based dialogue genuinely stalls with no new facts changing positions, or when resolving it requires a human decision (an upstream requirement/design gap, a behavior or contract change, or a real tradeoff).

Batch related replies from the same review together rather than splitting them across extra turns.

## Produce the filtered report

Keep only items backed by verified evidence, preserving the concrete context needed to act on each:

- **Verified findings:** Confirmed defects and meaningful improvements to fix, stripped of false positives and over-defensive framing.
- **Unresolved issues for human judgment:** Findings where dialogue stalled with no new evidence, or issues involving an upstream requirement/design gap, a behavior/contract change or a real tradeoff, with both sides' evidence and concrete options.

If every finding was withdrawn or dropped as noise and the review passes, no findings remain and no further repair is needed.
