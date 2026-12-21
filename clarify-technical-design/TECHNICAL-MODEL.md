# Technical Model: Authoring and Review Standard

Use these criteria to author and review the technical model.

- The consuming skill supplies the working method; the registered `artifact-layout` skill supplies artifact locations and ownership; the registered `diagramming` skill supplies diagramming conventions.
- Resolve this resource through the registered `clarify-technical-design` owner.
- Selective imports include named sections and their subsections, not the owner's workflow.

## Purpose and completeness

Write the technical model as a human-readable design document first, and as an implementation basis second.
Express complex behavior through structure, states, flows and sequences so a human reader can understand and review the design without mentally executing code.

Settle consequential design choices within scope.
Keep the model at the design level, and leave routine internal mechanics to implementation.
Specify exact timing, ordering or internal steps only when correctness depends on them.
If an edge case requires complex internal workarounds, simplify the design boundary while keeping requirements and correctness intact.

- Resolve structure, representations, algorithms, contracts, coordination and failure handling.
- Include a complete file-responsibility tree.
- Show macro and micro Mermaid topology and sequences, with concurrency semantics.
- Provide complete data definitions and interface contracts.
- Include a project-grounded macro-flow test plan.

## Approved basis and decision rationale

Explain the design's basis and key choices.
Make implementation constraints explicit.

- Identify governing requirements, approved decisions and scope. When code conflicts with approved decisions, the decisions take precedence.
- Explain the purpose, rationale, tradeoffs and consequences of key decisions.
- State ownership, invariants, collaboration and resource constraints, plus applicable repository conventions.
- Record the compatibility stance (required compatibility or explicit no-compatibility/direct-replacement decision) and its basis.

## Concrete design realization

The model describes the concrete design, not only technical direction:

- Topology and sequences.
- Declarations and interfaces.
- File responsibilities.

### Coherent macro-to-micro realization

Micro design realizes the macro topology and technical direction.

- Complete behavior spans state owners, foundational operations and consumers.
- Consequential interruption and recovery paths are defined.
- Data, interfaces and sequences are coherent under stated premises. Normal flows and decisive counterexamples support their consistency.
- Working assumptions are distinguishable from design decisions.

## File organization and responsibility tree

Describe the complete repository-relative target tree, not just changed files.

- Assign responsibilities to scoped production, contract, integration and test files.
- Map participating definitions and operations to their owners.
- Identify removals, relocations and migrated callers.

## Macro runtime and collaboration model

The model includes macro topology and sequence diagrams.

### Topology

- Topology diagrams show actual processes, contained modules, external participants and their responsibilities.
- Cross-boundary communication mechanisms and contracts are defined.

### Data flow and state authority

- Data ownership and flow are clear:
  - Each core state converges on one authoritative owner and minimal update paths.
  - Consumers and derived views read authoritative state instead of recomputing it.
- Consistency requirements are explicit:
  - Keep guarantees as simple as requirements allow.
  - Prefer single-authority reads or bounded staleness over extra synchronization.
  - Add stronger guarantees only where required.
- Crossing representations and payload mappings are defined.

### Concurrency and ordering

- Execution contexts, allowed overlap, coordination mechanisms and ordering are explicit.
- Resource lifetime, capacity and failure behavior are defined where they affect scoped guarantees.

### Sequences

- Sequence diagrams cover distinct interaction patterns, including meaningful alternatives and failure paths.
- Participants, calls/messages, responses, completion and ordering agree with topology and contracts.

## Micro object and collaboration model

The model includes micro topology and sequence diagrams.
Micro views describe complete behavior within closed-loop groups.

### Topology and ownership

- Collaborating modules, objects and definitions have clear responsibilities and state ownership:
  - Keep authoritative state updates on narrow paths.
  - Read paths and non-authoritative callers do not implicitly advance state or silently fall back to recomputing it.
- State refresh and consistency follow the macro guarantee with minimal coordination, avoiding redundant sync or repair paths.
- Their relationships and mappings to files and macro participants are clear.

### Sequences and operations

- Sequences show concrete operations, data and state transitions that realize macro scenarios.
- Normal flows and consequential failure paths are described across collaborating owners.

## Complete data-structure definitions

Data definitions, including internal types, are presented in fenced code blocks.

- Key data structures, state semantics and creation/update/consumption lifecycles are clear.
- Define public and interface data structures, plus internal types that represent key module state, stored data or cross-boundary contracts. Leave routine local helper structs and temporary implementation state to the implementer.
- Model lifecycle transitions as states and flows rather than explaining chains of interacting internal flags in prose.

## Complete interface contracts

Interfaces are presented as concrete callable signatures or native protocol declarations in fenced code blocks.

- Cover public, cross-module, cross-owner and protocol boundaries. Leave private helper splits and internal parsing, validation or rollback helpers to the implementer.
- Behavior for callers and implementers is clear, including preconditions, state effects, success and consequential errors.
- Inputs, results, ownership and lifetime are defined.
- Completion, concurrency and applicable compatibility or quantitative constraints are explicit.
- Completeness belongs to the whole model, not to long method-body narratives under each signature. Put multi-step lifecycles, state transitions and cross-actor flows into state, flow or sequence diagrams (following `diagramming`), and state only the boundary contract, preconditions, state effects and key invariants under the signatures.

## Test plans

The overall integration test plan covers complete requirement scenarios and interactions across closed-loop groups.

Each group's internal test plan covers its operations, state transitions and failure boundaries.

## Document integration and readability

Integrate the current design into canonical sections so a reader can verify it without reconstructing a conversation or work diary.

- Keep key rules, constraints, rationale and relevant verification outcomes inside the flows, contracts or decisions they explain.
- State each rule or boundary once in its best view: diagrams for structure, order and state; tables for matrices and comparisons; plain prose for intent and causal logic; lists only for genuine parallel items. Reference shared points instead of repeating them across sections.
- Do not narrate diagrams step by step in prose or bullets. Use surrounding prose only for intent, invariants or rationale that the diagram does not already show.
- Present resolved choices as current design, not undecided options or amendment history.
- Use file-level links and identify specific symbols or sections by name; do not use line numbers or line-based links.

### Anti-patterns

| Anti-pattern | Appropriate treatment |
| --- | --- |
| Detached or redundant list chapters (such as top-level rule lists, "Key points", "Constraints" or "Notes" that repeat downstream sections or pull micro details into macro docs) | Fold missing rules into their owning section, move micro details to their owning group, and delete redundant restatements. |
| Process diaries, investigation chronologies, Git operations, check-run reports or repeated verification disclaimers | Keep operational logs out of the model. Beside the affected decision or contract, state only the current baseline effect, guarantee limit or evidence that justifies the design; report check limits with review evidence. |
| Implementation details in the model: narrating function bodies (numbered or prose), explaining interacting internal flags instead of states, listing private helpers, or copying private fields and internal call expressions | Lift lifecycles, branching and coordination into state, flow or sequence diagrams (following `diagramming`), keep only boundary contracts and invariants in prose or tables, and leave routine internal mechanics to the implementer. |
| Overloaded units: semicolon-chained paragraphs, dense bullets or giant table cells packing multiple scenarios, branches, numbered sub-steps or text-only patches | Use diagrams for flows, states and collaboration. Keep tables to one scenario or rule per row with concise cells. Use plain short prose for rationale and short bullets only for parallel items. |

## Delivery criteria

- No unresolved consequential design choice prevents implementation.
