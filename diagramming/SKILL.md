---
name: diagramming
description: Use when authoring, updating or reviewing diagrams and visual previews (Mermaid, static SVG, or self-contained HTML) to choose views, apply semantic colors and visual hierarchy, and keep visuals readable across themes.
---

# Diagramming

Author, refine and review visual models so structure, relationships, flow, sequence, state, layout and boundaries are clear at a glance.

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
| Spatial layout, geometry, coordinates, packet or memory structure | Static SVG (only when Mermaid cannot express the geometry) |
| UI layout, responsive structure or interactive state preview | Self-contained HTML preview (only when text, Mermaid and static SVG cannot show layout or interaction clearly) |
| Benefits, costs and constraints | Comparison table |

Prefer Mermaid for relational diagrams because it lays out automatically and diffs cleanly. Escalate to static SVG only for geometry or spatial layout, and to self-contained HTML only for UI layout or interactive state previews.

### Use local visuals for detailed rules

Diagrams are not only for top-level architecture or end-to-end overview sections. Use focused local diagrams or concise matrices right inside detailed rule sections when text would otherwise stack conditions or transitions:

- **Multi-condition gating or branching:** embed a small `flowchart` decision chain instead of chaining conditions with semicolons.
- **Per-entity or record lifecycles:** embed a focused `stateDiagram-v2` showing creation, freeze, update, expiration or invalidation transitions.
- **Ordering and partial-failure rules:** embed a short `flowchart` or local `sequenceDiagram` showing commit order and fallback paths.
- **Multi-dimensional permission or eligibility rules:** use a compact matrix table with one concise outcome per cell instead of prose paragraphs inside cells.
- **Skip filler visuals:** keep single rules, simple constraints or pure decision rationale in short plain prose.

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

## Static SVG diagrams

- **Keep SVG static and self-contained:** Set an explicit `viewBox` (typically width `<= 1000` with readable body-sized labels) and leave clear spacing so labels never overlap or clip. Do not use `<script>`, animations, `<foreignObject>` or external `href`, font or image links.
- **Keep colors portable across viewers:** Explicitly pair `fill`, `stroke` and high-contrast text `color` using a restrained semantic palette. Do not paint a solid page background or rely on client-only CSS variables in durable `.svg` files.
- **Match the delivery form to the viewer:** In durable Markdown documents, save the diagram as a workspace asset (such as `assets/<name>.svg`) and link it with relative Markdown image syntax (`![Caption](assets/<name>.svg)`) so GitHub, editors and browsers render it instead of raw XML. Use inline `svg` fenced blocks only in live chat when the active client renders them.

## Self-contained HTML previews

- **Keep Markdown as the sole authority:** HTML previews illustrate UI layout, visual hierarchy or interactive state transitions for human alignment. Never hide business rules, state invariants or interface contracts inside HTML, CSS or JS; state them completely in the owning Markdown specification.
- **Keep previews lightweight and offline:** Use one self-contained `.html` file with inline CSS and minimal inline JS for the states under review. Do not load external CDNs, remote fonts, frameworks or build steps, and do not turn a visual preview into premature production code.
- **Keep raw HTML out of Markdown:** Do not paste raw HTML markup into Markdown documents or chat prose. In live chat, display the standalone `.html` file through the active client's embedded preview when supported (such as `<iframe>`), or share its path. In durable documents, link it with a relative Markdown link (`[Preview](assets/<name>.html)`).
- **Keep unconfirmed previews out of model commits:** Write an unconfirmed interactive preview to a temporary path outside the confirmed model commit. Move confirmed previews into workspace `assets/<name>.html` and commit them together with the confirmed write.

## Keep diagrams readable

- Answer one visual question or abstraction level per diagram; split dense views instead of crowding everything onto one canvas.
- Keep node and edge labels concise, using `<br/>` line breaks instead of wide single-line strings.
- Keep participants, transitions, boundaries and failure paths consistent with the accompanying prose and contracts.

## Verify and review

- **Authoring:** Prefer available rendering or browser tools to visually inspect Mermaid, SVG or HTML outputs for layout, overlap, clipping, color contrast and interactive states. If no rendering tool is available, verify source syntax, coordinates, contrast and semantics directly and report the limit rather than searching for a separate renderer. Explain key implications alongside the visual.
- **Independent review:** Inspect rendered views (or source when no renderer is available) against the model, `artifact-layout` and this skill; note missing rendering tools without blocking `Pass`. Verify that SVG and HTML attachments agree with the Markdown specification and do not hide authoritative rules. Block `Pass` only for semantic inaccuracy, hidden unstated rules, unreadable contrast or missing distinctions that obscure meaning—not for subjective color taste or minor styling preferences.
