# Technical Model: Authoring and Review Standard

Use these criteria to author and review the technical model.

- The consuming skill supplies the working method; `artifact-layout` supplies artifact locations and ownership; `diagramming` supplies diagramming conventions.
- Resolve this resource through the registered `clarify-technical-design` owner.
- Selective imports include named sections and their subsections, not the owner's workflow.

## Purpose and completeness

Settle consequential design choices within scope.
Leave ordinary implementation choices to the implementing model.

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

- Data ownership and flow are clear.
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

- Collaborating modules, objects and definitions have clear responsibilities and state ownership.
- Their relationships and mappings to files and macro participants are clear.

### Sequences and operations

- Sequences show concrete operations, data and state transitions that realize macro scenarios.
- Normal flows and consequential failure paths are described across collaborating owners.

## Complete data-structure definitions

Data definitions, including internal types, are presented in fenced code blocks.

- Key data structures, state semantics and creation/update/consumption lifecycles are clear.

## Complete interface contracts

Interfaces are presented as concrete callable signatures or native protocol declarations in fenced code blocks.

- Behavior for callers and implementers is clear, including preconditions, state effects, success and consequential errors.
- Inputs, results, ownership and lifetime are defined.
- Completion, concurrency and applicable compatibility or quantitative constraints are explicit.
- State boundary contracts, invariants and non-obvious collaborator semantics once in their best view (signatures for contracts, sequences for order, tables for failure boundaries); leave function-body control flow, local names and internal helper flags to the implementer.

## Test plans

The overall integration test plan covers complete requirement scenarios and interactions across closed-loop groups.

Each group's internal test plan covers its operations, state transitions and failure boundaries.

## Document integration and readability

Integrate the current design into canonical sections so a reader can verify it without reconstructing a conversation or work diary.

- Keep key rules, constraints, rationale and relevant verification outcomes inside the flows, contracts or decisions they explain.
- State each rule or boundary once in its best view: diagrams for structure, order and state; tables for matrices and comparisons; plain prose for intent and causal logic; lists only for genuine parallel items. Reference shared points instead of repeating them across sections.
- Present resolved choices as current design, not undecided options or amendment history.
- Use file-level links and identify specific symbols or sections by name; do not use line numbers or line-based links.

### Anti-patterns

| Anti-pattern | Appropriate treatment |
| --- | --- |
| Detached or redundant list chapters (such as "Key points", "Constraints" or "Notes" sections that dump rules missing from the body or repeat what prose and diagrams already state) | Fold missing rules into their owning flow, contract or decision prose, and delete redundant restatements. |
| Process diaries, investigation chronologies, Git operations, check-run reports or repeated verification disclaimers | Keep operational logs out of the model. Beside the affected decision or contract, state only the current baseline effect, guarantee limit or evidence that justifies the design; report check limits with review evidence. |
| Step-by-step pseudocode, local variable names, internal helper flags or log literals in interface contracts | State boundary invariants, ordering constraints and failure semantics once in signatures, sequences or failure matrices, leaving function-body mechanics to the implementer. |
| Dense semicolon-chained jargon paragraphs, or flat bullet dumps replacing causal explanation | Use plain, complete sentences with clear subjects for narrative and rationale, tables for structured cases and short bullets only for genuine parallel items. |

## Delivery criteria

- No unresolved consequential design choice prevents implementation.
