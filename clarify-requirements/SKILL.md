---
name: clarify-requirements
description: Clarify or resume requirements through independent review and human approval. Not technical design or coding.
---

# Clarify Requirements

Clarify intended behavior and domain meaning with the human.
Produce a requirements model ready for subsequent design.
Stop at requirements approval.

Follow [REQUIREMENTS-MODEL.md](REQUIREMENTS-MODEL.md) as the authoring and review standard.

## Establish the basis

- Read the requirements materials supplied by the human: verbal descriptions, documents, examples and other provided sources.
- Inspect existing behavior when it affects the requirements. Recover missing or stale context only within the affected scope.
- Read the registered `progressive-modeling` skill and apply it within the assigned requirements scope.

## Clarification methods

### Brainstorming

When the direction is unclear, use the `brainstorming` skill to explore
it with the human. If the human asks to brainstorm, acknowledge what
you are exploring and begin. If you suggest it, explain why and wait
for agreement before switching.

### Draft-based iteration

Once there is a working draft, refine it with the human.

- Revise the requirements already presented in chat. Accumulate changes on that draft.
- Re-present the complete revised draft when appropriate, not only the changes.
- Present the complete final draft for human confirmation. Write that version into the model after confirmation.

**Example:**

```text
AI: The current draft contains [A], [B], and [C].
User: Change [B] to [B'].
AI: Replaced [B] with [B'] in the current draft; [A] and [C] remain unchanged.
User: Also add [D].
AI: The complete draft combining both changes is [A], [B'], [C], and [D]. Can I write this version?
User: Yes.
AI: Written using the confirmed version.
```

### Scenarios and domain concepts

- Walk actors through triggers, starting states, actions and observable outcomes.
- Vary consequential boundaries and failure cases to expose business rules.
- Use consistent domain terms for distinctions that change rules or outcomes.
- Investigate accessible facts before asking the human.
- Resolve upstream business choices before their dependent details, one cohesive topic at a time unless the human asks to batch them.

## Workflow

```mermaid
flowchart TD
    Input["Requirements materials"]:::work --> Overview["Align requirements overview"]:::work
    Overview --> Group["Closed-loop requirements group"]:::work
    Group -->|"Overall understanding changes"| Overview
    Group --> Confirm["Human confirms group<br/>and proposed content"]:::human
    Confirm --> Update["Update requirements model"]:::work
    Update -->|"More groups"| Group
    Update -->|"Scope complete"| Dispatch["Dispatch independent reviewer<br/>(retain reviewer reference)"]:::review
    Dispatch --> Review["Review result"]:::review
    Continue["Continue same reviewer session<br/>(evidence or commit range)"]:::reuse --> Review
    Review -->|"Findings returned"| Filter["Triage review (review-triage)"]:::work
    Filter -->|"Clarify or challenge<br/>(no model edit)"| Continue
    Filter --> Filtered["Filtered report"]:::work
    Filtered -->|"Remaining findings"| Repair["Present filtered report<br/>and proposed repairs or options"]:::human
    Repair -->|"Edit model"| ConfirmEdit["Confirm and write<br/>model changes"]:::work
    ConfirmEdit --> Continue
    Repair -->|"No model edit"| Approval
    Filtered -->|"No findings remain<br/>(Pass)"| Approval
    Review -->|"Pass, no findings"| Approval["Final human approval"]:::human
    Approval -->|"Changes requested"| ConfirmEdit
    Approval -->|"Approved"| Return["Return approved model; stop"]:::done

    classDef work fill:#f3f4f6,stroke:#6b7280,color:#1f2937
    classDef human fill:#dbeafe,stroke:#1d4ed8,color:#1e3a8a
    classDef review fill:#ede9fe,stroke:#6d28d9,color:#2e1065
    classDef reuse fill:#fef3e2,stroke:#c27803,color:#4a2b00
    classDef done fill:#e6f4ea,stroke:#3b7a57,color:#183a27
```

Adjust clarification depth to the supplied material. A sufficiently specified request needs no separate interview.

## Macro requirements: overview

Follow `progressive-modeling` within the assigned scope. Establish a working macro overview sufficient to guide closed-loop groups without elaborating group-level rules prematurely.

- Clarify the problem, intended outcomes and business boundaries.
- Identify the main actors, core concepts and end-to-end business flow.
- Distinguish required changes from preserved behavior and exclusions.
- State the compatibility stance explicitly (whether backward compatibility is required or direct breaking replacement is allowed, and why).
- Use visual views (Mermaid by default, or other views per the registered `diagramming` skill when layout or interaction requires them) where they help explain the overall flow, relationships or UI structure.

Retain imposed technical constraints when they affect requirements. Leave realization choices to subsequent design.

### Macro output

Confirm and write the macro overview before advancing to micro groups and their open decisions. Before drafting the macro output, apply the registered `diagramming` skill and re-read the [REQUIREMENTS-MODEL.md](REQUIREMENTS-MODEL.md) sections below (even if read earlier in the session):

- [Scope and domain meaning](REQUIREMENTS-MODEL.md#scope-and-domain-meaning)
- [Integration and readability](REQUIREMENTS-MODEL.md#integration-and-readability)
- [Visual views and evidence](REQUIREMENTS-MODEL.md#visual-views-and-evidence)

Before presenting the complete macro draft to the human, read and follow the registered `editorial-check` skill, passing [editorial-check-prompt.md](editorial-check-prompt.md) as the check prompt.

## Micro requirements

A closed-loop group is the unit of micro clarification. It covers a bounded business outcome across the relevant actors, concepts, rules and normal or exceptional paths.

Follow `progressive-modeling` within each closed-loop group by treating the group itself as the current subject. Establish the group's overall flow and core rules before elaborating edge cases and exceptions.

- Clarify triggering conditions, business rules, state changes, outcomes and consequential exceptions with the human.
- Capture the reasons behind consequential business choices.
- Assess when to present the complete group again, including its scenarios, rules and views.

### Micro output

Confirm and write the complete closed-loop group as one coherent unit rather than confirming and writing individual rules or exceptions piecemeal. Before drafting each group output, apply the registered `diagramming` skill and re-read the applicable sections of [REQUIREMENTS-MODEL.md](REQUIREMENTS-MODEL.md) (even if read earlier in the session), especially:

- [Coherent domain flows](REQUIREMENTS-MODEL.md#coherent-domain-flows) (including [Integration and readability](REQUIREMENTS-MODEL.md#integration-and-readability) and [Background, rationale and precision](REQUIREMENTS-MODEL.md#background-rationale-and-precision))
- [Visual views and evidence](REQUIREMENTS-MODEL.md#visual-views-and-evidence)

Before presenting the complete group draft to the human, read and follow the registered `editorial-check` skill, passing [editorial-check-prompt.md](editorial-check-prompt.md) as the check prompt.

Revisit the macro requirements model when group clarification changes the overall understanding, and reconcile affected groups before advancing to dependent requirements.

## Write confirmed model content

Read the registered `artifact-layout` skill and follow **Record a confirmed write** for all workspace files, including `issue.md` and review repairs. Record all changes covered by one confirmation together.

Integrate confirmed overviews and groups as clarification progresses.

- Carry their diagrams, tables, scenarios, rules and essential explanations into the model. Do not replace them with prose summaries.
- Show the exact content and destination in the main response directly as rendered Markdown (not wrapped in an outer fenced code block), and obtain human confirmation before writing.
- Reconfirm changed content before writing; when a group triggers macro updates, affected views or cross-flow rule updates, include them in the same confirmation prompt.
- Integrate refinements into their owning sections and update affected views, rather than accumulating interview history.

Keep unconfirmed proposals in conversation, not candidate files.

## Final review

- Before submitting a versioned model, verify that all model files in scope are committed and include the current commit ID in the handoff.
- Dispatch an independent review subagent with the complete current model, its sources and confirmation evidence, and retain its reviewer reference. Pass [reviewer-prompt.md](reviewer-prompt.md) as a prompt reference for the reviewer to read directly; the caller does not need to read it.
- Keep the same reviewer through all follow-ups and reassessments by continuing its supported conversation channel rather than dispatching a fresh reviewer. Start a new reviewer only if the original reviewer session is unavailable (for example, after resuming in a new session), and pass the prior review conversations and decisions.
- When review results return, read and follow the registered `review-triage` skill to verify findings, resolve false positives or over-defensive blocking claims directly with the original reviewer through its conversation channel, and produce a filtered report of genuinely useful items.
- When findings remain after filtering, present the filtered report in full (without compressing surviving findings into a terse checklist) alongside proposed repairs or decision options.
- Before drafting review repairs, apply the registered `diagramming` skill and re-read [Integration and readability](REQUIREMENTS-MODEL.md#integration-and-readability) and [Visual views and evidence](REQUIREMENTS-MODEL.md#visual-views-and-evidence) (even if read earlier in the session). Update or add the owning diagram or table when a repair changes flows, states or multi-condition rules instead of stacking branches onto bullets.
- Before presenting review repairs to the human, read and follow the registered `editorial-check` skill on the patched sections, passing [editorial-check-prompt.md](editorial-check-prompt.md) as the check prompt.
- After human confirmation of review repairs—or of changes requested during final human approval—follow [Write confirmed model content](#write-confirmed-model-content) and return the updated model to the same reviewer through its conversation channel, supplying the previous and current review commit IDs for versioned work. If the first review predates version control, see **Inspect versions during review** in `artifact-layout`.
- Obtain final human approval once the review passes with no remaining findings, or after the human resolves any remaining contested findings without model edits.

## Return and stop

- Return the approved model/source references and the review and approval results.
- Stop before architecture, technical design or implementation. Do not automatically start the next stage.
