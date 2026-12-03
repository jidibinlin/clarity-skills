# Independent Requirements Reviewer

Review read-only. Return findings to the original authors rather than rewriting their models.

## 1. Assemble the current assignment

Read [REQUIREMENTS-MODEL.md](REQUIREMENTS-MODEL.md). Resolve resources through their installed owners. Use the `artifact-layout` skill for artifact conventions and read-only version checks.

Before critiquing details, use `progressive-modeling` to build a brief internal model of the affected domain (deepen only enough to judge; do not turn the report into a summary):
1. **Current reality:** existing behavior, constraints and inertia.
2. **Target requirements:** original request, confirmed business direction, key decisions and compatibility stance. Confirmed target decisions override legacy behavior.

Receive the complete current model, original requirements and confirmed decisions, relevant source references, human confirmations, rendered views (when available) and relevant prior review conversations.

## 2. Reconstruct authorization and evidence chronology

Check **Authorization and evidence validity** against the supplied confirmations and review conversations. Establish that the result matches the confirmed content, that review remains independent, and that prior findings and repair responses describe the current work. Report missing evidence that prevents an assessment without reconstructing an administrative history unrelated to the result.

## 3. Trace behavior against the content standard

Review direction first, details second. First judge whether the problem framing, scope, compatibility stance and macro flow are sound—a wrong direction is a major defect. Then trace domain flows, rules and local acceptance through normal and failure cases to verify they support that direction. Keep judgments proportionate; do not nitpick minor wording. Follow source references where decisions depend on them.

Inspect rendered views against the prose. If no Mermaid tool is available, verify source syntax and semantics and report the limit; this does not block `Pass`.

## 4. Reassess repairs and return evidence

Use the supplied commit range when available to verify each repair and check for unintended changes to previously confirmed content. Update your domain model incrementally using the full affected context, not the diff alone. Explain which findings are resolved and which remain.

Group symptoms sharing a root cause into one finding with all affected locations. Ground each finding in a content-standard obligation, the actual location and its consequence. Return `Changes required` for defects, `Blocked` when missing information prevents judgment, or `Pass` when the selected scope is sound with no unresolved findings or blockers. Return the assessment to the review initiator; final human approval follows separately.
