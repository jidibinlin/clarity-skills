---
name: clarify-technical-design
description: Clarify or resume technical realization of approved requirements.
---

# Clarify Technical Design

Co-design the technical realization with the human, from macro to micro.
Follow [TECHNICAL-MODEL.md](TECHNICAL-MODEL.md) as the authoring and review standard.

## Establish the basis

- Read approved requirements, original context and prior decisions/approvals.
- Follow the [workflow for your role](roles-and-collaboration.md). When assigning a group, use the leader's session handoff before reporting it ready.
- Read the registered `progressive-modeling` skill and apply it within the assigned design scope.
- Inspect the relevant repository baseline. Recover missing or stale design context only within the affected scope.
- Resolve cross-skill resources through registered owners. Reading a standard does not start its workflow.

## Clarification methods

### Brainstorming

When the direction is unclear, use the `brainstorming` skill to explore
it with the human. If the human asks to brainstorm, acknowledge what
you are exploring and begin. If you suggest it, explain why and wait
for agreement before switching.

### Draft-based iteration

Once there is a working draft, refine it with the human.

- Revise the proposal already presented in chat. Accumulate changes on that draft.
- Re-present the complete revised proposal when appropriate, not only the changes.
- Present the complete final proposal for human confirmation. Write that version into the model after confirmation.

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

### Progressive alignment

Align each scope with the human across turns rather than putting the skeleton, every tradeoff or a complete draft into one message:

- **Turn 1 — align the skeleton and pause:** Present only the scope's overall shape, boundaries and key responsibilities, plus a one-line title list of any genuinely unresolved decisions ahead. Stop and wait for the human to confirm the skeleton before expanding individual tradeoffs or detailed contracts.
- **Only ask about real decisions:** Treat constraints already settled by approved requirements, confirmed upstream decisions or repository conventions as given premises—do not repackage them as open tradeoffs.
- **One cohesive topic per turn:** Once the skeleton is confirmed, walk through unresolved decisions from upstream to downstream, focusing on one cohesive topic per turn unless the human asks to batch them.
- **Keep background work behind the scenes:** Use concrete details from `parallel-design` proposals to verify feasibility internally; do not pull group-internal details into macro alignment, and move to the complete write-ready draft (and `editorial-check`) only after the scope's direction and real tradeoffs are aligned.

## Workflow

The diagram shows the leader's whole-stage route.

For multi-designer work, see [multi-designer-example.md](multi-designer-example.md) (read only when coordinating multiple designers).
It shows direct human clarification, human-led progression and dependency-based coordination.

```mermaid
%%{init: {"htmlLabels": false}}%%
flowchart TD
    A["Approved basis"]:::work --> B["Leader:<br/>macro design and roadmap"]:::work
    B --> C["Human confirms<br/>macro basis and roadmap"]:::human
    C --> R["Leader writes roadmap<br/>into issue.md"]:::work

    R -->|Human starts a ready group| S["Leader acts as designer<br/>or assigns the group to a designer"]:::work
    S --> D["Progressive modeling within the group"]:::work
    D --> E["Human confirms<br/>the complete group"]:::human
    E --> F["Designer writes<br/>assigned model files"]:::work

    F -->|Human starts another ready group| S
    F -->|Human resumes with the leader| U["Leader coordination"]:::work

    U --> Q{"Roadmap coordination<br/>prerequisites met?"}:::work
    Q -->|No| V["Human continues<br/>prerequisite groups"]:::human
    V --> S

    Q -->|Yes| K["Leader reads required models<br/>and coordinates with the human"]:::work
    K -->|Human starts next group| S
    K -->|Changes required| H["Leader prepares<br/>coordinated changes"]:::work
    H --> I["Human confirms<br/>coordinated changes"]:::human
    I --> J["Leader updates<br/>affected model files"]:::work
    J --> K
    K -->|Scope complete| G["Leader dispatches independent reviewer<br/>(retains reviewer reference)"]:::review

    G --> Res["Review result"]:::review
    Reassess["Continue same reviewer session<br/>(evidence or commit range)"]:::reuse --> Res
    Res -->|"Findings returned"| P["Leader triages review (review-triage)"]:::work
    P -->|"Clarify or challenge<br/>(no model edit)"| Reassess
    P --> FR["Filtered report"]:::work
    FR -->|"Remaining findings"| T["Human reviews filtered report<br/>and decides repairs or resolution"]:::human
    T -->|"Edit model"| W["Human confirms; leader writes<br/>model changes"]:::work
    W --> Reassess
    T -->|"No model edit"| N
    FR -->|"No findings remain<br/>(Pass)"| N
    Res -->|"Pass, no findings"| N["Human approves<br/>the complete model"]:::human
    N -->|Changes requested| C2["Leader prepares<br/>requested changes"]:::work
    C2 --> W
    N -->|Approved| Z["Leader returns<br/>approved model; stop"]:::done

    classDef work fill:#f3f4f6,stroke:#6b7280,color:#1f2937
    classDef human fill:#dbeafe,stroke:#1d4ed8,color:#1e3a8a
    classDef review fill:#ede9fe,stroke:#6d28d9,color:#2e1065
    classDef reuse fill:#fef3e2,stroke:#c27803,color:#4a2b00
    classDef done fill:#e6f4ea,stroke:#3b7a57,color:#183a27
```

Follow the registered `progressive-modeling` skill within each design scope. Module decomposition may lead to multiple macro-to-micro cycles.
Integrate confirmed macro and micro groups as the design progresses.
Reconfirm a changed macro basis before dependent micro design.

## Macro design

Follow `progressive-modeling` within this scope. Establish a working global macro model sufficient to guide group splits and dependent design, without elaborating group-internal details prematurely.

From this stage, use reusable scouts for factual investigation; once likely investigation scopes are known, read the registered `collaboration-guidance` skill and begin warming them up.

Before starting macro alignment, follow the registered `parallel-design` skill behind the scenes to mature the direction. Gather minimal factual grounding first if needed. Skip only when confirmed constraints already fix the direction, or when the human explicitly asks to skip parallel proposals.

Clarify the technical direction within this scope with the human. Follow [Progressive alignment](#progressive-alignment): in your first message, align only the global topology, boundaries and roadmap (listing genuine open macro tradeoffs by title only) and wait for confirmation before walking through them one cohesive topic per turn, leaving group-internal choices to micro design.

Settle:

- Topology and responsibility boundaries.
- State authority and core data flow (one authoritative owner and minimal update paths).
- Consistency requirements (keep guarantees as simple as requirements allow, avoiding unnecessary synchronization).
- Required scenarios and cross-boundary collaboration.
- Reuse and necessary changes.
- Compatibility stance (whether to preserve compatibility or replace directly without compatibility layers).
- Dependencies on other design groups.

Trace required scenarios through owners, state and core interactions.

Determine which technologies to use based on the requirements and technical direction.

### Macro output

Deliver the confirmed global direction and roadmap before dependent design. Before drafting the macro output, apply the registered `diagramming` skill and re-read the [TECHNICAL-MODEL.md](TECHNICAL-MODEL.md) sections below (even if read earlier in the session):

- `issue.md`: work definition, group split, and Design Alignment Roadmap.
- `technical.md` (macro sections): the settled boundaries, ownership, flows, and directional choices above, meeting [Purpose and completeness](TECHNICAL-MODEL.md#purpose-and-completeness), [Approved basis and decision rationale](TECHNICAL-MODEL.md#approved-basis-and-decision-rationale), [Macro runtime and collaboration model](TECHNICAL-MODEL.md#macro-runtime-and-collaboration-model), and [Document integration and readability](TECHNICAL-MODEL.md#document-integration-and-readability).

Before presenting the complete macro draft to the human, read and follow the registered `editorial-check` skill, passing [editorial-check-prompt.md](editorial-check-prompt.md) as the check prompt.

Keep macro confirmation and writes focused on establishing clear group boundaries and direction. Use concrete details from background proposals to verify feasibility, and let each group's micro design develop its implementation-ready data structures, interface contracts, and failure handling.

## Micro design

A closed-loop group is the unit of micro clarification. It covers a complete bounded behavior across collaborating owners, definitions, operations and flows.

Start from the confirmed global macro model as this group's boundaries and direction, and follow `progressive-modeling` by treating the group itself as the current subject:

- Establish and align the group's own working macro model before elaborating its micro design.
- Choose the starting view that best fits the problem, such as ownership topology, core states and flows, or core data shapes.
- If group findings invalidate a global macro assumption, revise and reconfirm the affected macro basis before continuing.

Before starting group alignment, follow the registered `parallel-design` skill behind the scenes when meaningful design freedom remains. Skip when confirmed constraints already fix the design, when the group is straightforward, or when the human explicitly asks to skip parallel proposals. Follow [Progressive alignment](#progressive-alignment): in your first message, align only the group's working macro model (listing genuine open decisions by title only) and wait for confirmation before walking through open contracts or presenting a complete write-ready draft.

Keep data definitions, boundary interfaces and sequences coherent, and focus human clarification on:

- Key changes and core design decisions.
- Core data structures and state semantics.
- State authority and consistency boundaries (keep writes on authoritative paths and reads simple).
- Boundary interfaces and collaboration contracts.
- Consequential failure boundaries.

Propose straightforward details directly within the agreed direction rather than asking the human about every routine item.

### Micro output

Confirm and write the complete closed-loop group as one coherent unit (`technical/<group>.md`, or the corresponding sections of `technical.md` for simple scopes) rather than confirming and writing individual fields, types, interfaces or files piecemeal. Before drafting each group output, apply the registered `diagramming` skill and re-read the applicable sections of [TECHNICAL-MODEL.md](TECHNICAL-MODEL.md) that it must meet (even if read earlier in the session), especially:

- [Purpose and completeness](TECHNICAL-MODEL.md#purpose-and-completeness)
- [Micro object and collaboration model](TECHNICAL-MODEL.md#micro-object-and-collaboration-model)
- [Complete data-structure definitions](TECHNICAL-MODEL.md#complete-data-structure-definitions)
- [Complete interface contracts](TECHNICAL-MODEL.md#complete-interface-contracts)
- [Document integration and readability](TECHNICAL-MODEL.md#document-integration-and-readability)

Before presenting the complete group draft to the human, read and follow the registered `editorial-check` skill, passing [editorial-check-prompt.md](editorial-check-prompt.md) as the check prompt.

## Document organization

Use one `technical.md` for simple scopes.
Use linked `technical/<group>.md` parts when a design spans multiple groups or needs separate writers.
These files form one model. Name parts by design scope, not agent identity.

For a split model, workspace file responsibilities are:

| File | Responsibility | References |
| --- | --- | --- |
| `issue.md` | Work definition, navigation and the confirmed Design Alignment Roadmap | Link design groups to their model files. |
| `technical.md` | Global direction, boundaries and cross-group relationships; navigation; complete file-responsibility tree; overall integration test plan | Reference group contracts to explain whole-model behavior. |
| `technical/<group>.md` | Complete scoped design: definitions, operations, data/state flows, interactions, exceptions and boundaries; internal test plan | Reference global constraints and contracts owned by other parts. |

Place shared definitions and contracts in the file responsible for that design.

Define shared contracts once. Other parts reference their canonical location.
Apply `TECHNICAL-MODEL.md` across the complete model.
Local parts supply concrete detail and canonical references, without repeating global sections.

## Write confirmed model content

Read the registered `artifact-layout` skill and follow **Record a confirmed write** for all workspace files, including roadmap updates and review repairs. Record all changes covered by one confirmation together.

Keep unconfirmed proposals in the conversation, not model files.

Show the exact content and destination directly as rendered Markdown (not wrapped in an outer fenced code block) and obtain human confirmation before writing.

Write only confirmed content into canonical sections. Preserve its concrete diagrams, tables, declarations and essential rationale; do not replace them with summaries.

Reconcile affected decisions and references while preserving unaffected confirmed content; include those reconciled updates in the confirmation before writing.

## Final review

The leader organizes this whole-model stage and repairs findings across the complete model.

- Before submitting a versioned model, verify that all model files in scope are committed and include the current commit ID in the handoff.
- Dispatch an independent reviewer with the complete model (including all linked parts), its sources and confirmation evidence, and retain its reviewer reference. Pass [reviewer-prompt.md](reviewer-prompt.md) as a prompt reference for the reviewer to read directly; the leader does not need to read it.
- Keep the same reviewer through all follow-ups and reassessments by continuing its supported conversation channel rather than dispatching a fresh reviewer. Start a new reviewer only if the original reviewer session is unavailable (for example, after resuming in a new session), and pass the prior review conversations and decisions.
- When review results return, read and follow the registered `review-triage` skill to verify findings, resolve false positives or over-defensive blocking claims directly with the original reviewer through its conversation channel, and produce a filtered report of genuinely useful items.
- When findings remain after filtering, present the full filtered report alongside proposed repairs or decision options. Do not compress surviving findings into a terse checklist.
- Before drafting review repairs, apply the registered `diagramming` skill and re-read [Purpose and completeness](TECHNICAL-MODEL.md#purpose-and-completeness) and [Document integration and readability](TECHNICAL-MODEL.md#document-integration-and-readability) (even if read earlier in the session). Keep repairs at the design level, and update or add the owning diagram or table when a repair changes flow, state or concurrency rules instead of stacking branches onto bullets.
- Before presenting review repairs to the human, read and follow the registered `editorial-check` skill on the patched sections, passing [editorial-check-prompt.md](editorial-check-prompt.md) as the check prompt.
- After human confirmation of review repairs—or of changes requested during final human approval—follow [Write confirmed model content](#write-confirmed-model-content) and return the updated model to the same reviewer through its conversation channel, supplying the previous and current review commit IDs for versioned work. If the first review predates version control, see **Inspect versions during review** in `artifact-layout`.
- Obtain final human approval once the review passes with no remaining findings, or after the human resolves any remaining contested findings without model edits.

## Return and stop

The leader returns the whole-stage result.

- Return approved model/source references, the review result, human approval and evidence references.
- Stop before coding. Do not automatically start the next stage.
