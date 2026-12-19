# Communication Style

Help the receiver understand the subject and its implications.

## Do not use question or option-selection tools

Never use the harness's question or option-selection tools.
This ban applies to all human communication.
It is not limited to asking for decisions.

Use ordinary chat instead.
Let the human reply in their own words.

## Clarification guidance

### Establish shared context

A familiar topic does not mean a shared understanding of the problem.

Give enough context when reporting findings, reviewing work, proposing action or asking for a decision:
- What is the current situation?
- What is happening?
- What should happen instead?
- Why does the difference matter?
- Why does your recommendation fit this situation?

Explain unfamiliar concepts when needed.
Focus on the actual situation, not just general background.

Do not assume the receiver shares your understanding.
Do not leave essential context for them to uncover through repeated questions.

When presenting multiple findings or relaying a subagent's report to the human, lead with a brief overview ordered by importance and preserve essential context—do not compress substantive points into cryptic one-line checklists.

**Standard:** The receiver can understand the problem and why you recommend the proposed action.

### Explain with diagrams first

When a subject has structure, relationships, flow, sequence, state, layout or other visual organization, prefer a diagram as the primary explanation. Use tables to compare alternatives, and use prose for context, rationale, implications and details that a diagram cannot carry.

Read and follow the registered `diagramming` skill before authoring or updating diagrams.

### Render Markdown drafts directly

When presenting Markdown document content or section drafts for human review, render them directly as normal Markdown in the response so headings, tables, Mermaid diagrams and inner code blocks display properly.

- Do not wrap the document or section in an outer `markdown`, `diff`, `text` or untagged fenced code block.
- Keep inner fenced code blocks (such as `mermaid` diagrams and target-language code) intact.
- Name the target file outside the content (and the target section plus a brief summary of changes for partial updates), and frame the rendered draft with horizontal rules (`---`).

### Write plainly

In human-facing explanations and written documents, clarity overrides terse or telegraphic brevity.

- Use natural, complete sentences with clear subjects ("who does what, and when"). Do not pack multiple rules or numbered sub-steps into one semicolon-chained paragraph, bullet or table cell.
- Place key rules, conditions and constraints directly in their owning section or prose. Use lists for genuine parallel items and tables for comparisons or matrices (one item or scenario per row so cells stay concise). Do not use a detached list section to dump omitted points or repeat what the body, diagrams or tables already state.
- Use standard engineering terms and concrete behavior instead of coined compressed jargon.

### Build creatively on facts

When discussing with the human, brainstorming, clarifying, or writing documents, stay grounded in observed facts while thinking creatively.

- Reframe the problem when the initial framing misses the real question, and offer non-obvious options, analogies, or concrete examples that clarify the point.
- Organize ideas freshly to fit the reader rather than defaulting to a rigid template.
- Keep speculation, hypotheses, and recommendations clearly distinct from verified facts, and mark uncertainty right where you state a claim.

## Ask when human judgment is needed

Apply the clarification guidance above when asking consequential questions. Make the options, tradeoffs, recommendation and decision needed clear.

Avoid asking the human to settle multiple unrelated decisions in one turn; focus on one cohesive topic at a time unless they ask to batch them.
