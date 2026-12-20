# Requirements and Domain Model: Content Standard

These criteria guide both construction and review of requirements. Import this resource through the installed `clarify-requirements` owner without invoking its workflow.

## Scope and domain meaning

The model explains the problem, affected actors, intended outcomes and selected scope. Existing/preserved, new and changed behavior are distinguishable, along with external responsibilities and exclusions. Confirmed target decisions take precedence over observed legacy behavior. The compatibility stance is explicit—whether backward compatibility is required or breaking changes are allowed, and why.

Concepts and relationships explain the rules: ownership, meaningful distinctions, relevant states and transitions. Behavior has clear triggers, conditions and observable outcomes, including consequential boundaries and failures. Material business choices are resolved rather than left for an implementer to guess.

Imposed technical constraints belong here when they affect the requirements; acknowledging a project constraint does not require specification of every implementation detail.

## Coherent domain flows

Related concepts, behavior and rules form a coherent account of who acts, what happens and why.

### Integration and readability

Keep the model a clean current account that is understandable without the conversation.

- Integrate confirmed refinements, rules, boundaries and exceptions into their owning concept or flow sections, rather than accumulating interview rounds, patch notes or detached "Key points" / "Constraints" list sections.
- State each rule once in its best view: diagrams for flows and relationships, tables for structured cases and comparisons, plain prose for intent and causal logic, and lists only for genuine parallel items. Do not repeat what prose, diagrams or tables already cover in a separate summary list.
- Write plain, complete sentences with clear subjects rather than dense telegraphic jargon or flat bullet dumps.

### Background, rationale and precision

Background and rationale are proportionate to what the reader needs to understand the decision. Consequential choices have their actual basis and relevant constraints, with accessible source references where needed. Facts, preferences and decisions are distinguishable. Numbers, conditions and exceptions retain their intended meaning.

## Visual views and evidence

Visual views (Mermaid by default, with static SVG or self-contained HTML previews when layout or interaction requires them) explain material flows, relationships, scope and UI behavior. They agree with the prose, distinguish changed and preserved behavior, make external responsibilities clear, and reflect actual rules across normal and exceptional paths.

The registered `diagramming` skill owns visual conventions and verification; preserve verification evidence alongside the model.

## Authorization and evidence validity

Specification content—including reconciled macro updates and affected cross-flow rules—has human confirmation before it is written; candidate content remains in conversation. The original author and independent original reviewer carry repairs through to Pass.

Review and final human approval concern the current result. Final approval is distinct from write consent and does not authorize the next stage. The registered `artifact-layout` skill owns workspace and artifact conventions.

## Review coverage

The whole selected scope is faithful to confirmed intent, coherent, clear on observable outcomes and boundaries, and usable for the next modeling stage. Its diagrams and decision basis support that account.
