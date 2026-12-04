---
name: diagramming
description: Use when authoring, updating or reviewing Mermaid diagrams to choose views, apply semantic colors and visual hierarchy, and keep diagrams readable across themes.
---

# Diagramming

Author, refine and review Mermaid diagrams so structure, relationships, flow, sequence, state and boundaries are clear at a glance.

## Choose the right view

| What to explain | Suggested view |
| --- | --- |
| Steps, conditions and branches | Mermaid `flowchart` |
| Call order, messages and asynchronous interaction | Mermaid `sequenceDiagram` |
| Lifecycles and state transitions | Mermaid `stateDiagram-v2` |
| Types, inheritance and composition | Mermaid `classDiagram` |
| Entity relationships and cardinality | Mermaid `erDiagram` |
| System structure, layers and topology | Mermaid `flowchart` with `subgraph` boundaries; `block-beta` when supported |
| Cloud services, resources and deployment groups | Mermaid `architecture-beta`; fall back to styled `flowchart` with `subgraph` boundaries when renderer support is limited |
| Benefits, costs and constraints | Comparison table |

## Use color and visual hierarchy for meaning

- **Encode semantics, not decoration.** Assign colors to meaningful distinctions in the subject—such as preserved vs. changed vs. new behavior, internal vs. external responsibilities, state or data owners, normal vs. failure paths, or execution boundaries. Keep each diagram to a small set of roles (typically 3–5) and reuse the same semantic mapping across related views in the same document.
- **Use a cohesive, restrained palette.** Pick harmonious, muted colors rather than harsh, saturated primary colors or unstyled monochrome boxes when elements play distinct roles.
- **Keep diagrams readable across light and dark viewers.** Avoid locking portable diagrams to a single global Mermaid `theme` (such as `theme: dark`). Whenever defining a custom node or container fill (`classDef` or `style`), explicitly pair `fill`, `stroke` and a high-contrast text `color` together so labels never disappear on either background. For `sequenceDiagram` overlays (`box` and `rect`), use low-opacity `rgba(...)` tints so text and lifelines stay legible in either theme.
- **Dual-encode key distinctions.** Pair color with non-color cues—dashed strokes (`stroke-dasharray`) or dashed arrows (`-.->`) for external, optional, deprecated or failure paths; distinct node shapes for actors, decisions and data stores; `subgraph` or `box` containers for ownership and process boundaries; and concise role labels—so meaning survives color-blind viewing, monochrome output and terminal ASCII rendering.
- **Keep roles self-evident.** When a diagram uses several color groups whose meanings are not obvious from container titles or node labels, add a compact legend or brief note beside the diagram.

## Styling patterns by view

- **`flowchart`, `stateDiagram-v2` and `classDiagram`:** Define reusable `classDef` classes and apply them with `:::` or `class` rather than repeating inline `style` rules. In `stateDiagram-v2`, apply styles to aliased states (`state "Label" as Id`) with separate `class Id <className>` lines rather than inline `:::`. Give `subgraph` containers subtle border and tint styling when separating processes, layers or trust boundaries so containers match the styled nodes inside them. Prefer dashed arrows (`-.->`) and semantic node classes over fragile numeric `linkStyle` indices unless highlighting a single stable critical or failure edge.
- **`sequenceDiagram`:** Group participants by process, service or trust boundary with `box rgba(...) <Boundary>`. Highlight distinct phases—such as normal flow, asynchronous work or failure and recovery paths—with `rect rgba(...)` blocks and `alt`/`opt` branches.
- **Views with narrower styling support (`erDiagram`, `block-beta`, `architecture-beta`):** Rely on clear grouping, naming and cardinality. When color-coded semantic separation is central to understanding, prefer a styled `flowchart` with `subgraph` boundaries.

## Keep diagrams readable

- Answer one visual question or abstraction level per diagram; split dense views instead of crowding everything onto one canvas.
- Keep node and edge labels concise, using `<br/>` line breaks instead of wide single-line strings.
- Keep participants, transitions, boundaries and failure paths consistent with the accompanying prose and contracts.

## Verify and review

- **Authoring:** Prefer the agent-provided Mermaid tool to render and visually inspect diagrams for layout, overlap, clipping and color contrast. If no Mermaid tool is available, verify source syntax and semantics directly and report the limit rather than searching for Chrome or a separate Mermaid MCP. Explain key implications alongside the diagram.
- **Independent review:** Inspect rendered views against the model and this skill; if no Mermaid tool is available, verify source syntax and semantics and note the limit without blocking `Pass`. Block `Pass` only for semantic inaccuracy, unreadable contrast or missing distinctions that obscure meaning—not for subjective color taste or minor styling preferences.
