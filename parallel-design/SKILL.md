---
name: parallel-design
description: Run reusable peer-tier design proposals behind the scenes to mature a design before presenting it to the human.
---

# Parallel Design

Generate independent, read-only proposals in parallel behind the scenes. This breaks single-model anchoring, catches blind spots early, and brings a more mature proposal to the human.

Reuse the same proposers across scopes in a design session so their loaded context is not wasted.

```mermaid
flowchart TD
    Config["1. Load proposer roster<br/>(parallel-design.yml → active harness)"]:::frame -->|"Missing or < 2 proposers"| Stop["Stop & report missing config<br/>(never silently downgrade)"]:::warn
    Config -->|"2+ peer-tier proposers"| Frame["2. Frame brief & hidden rubric<br/>(gather minimal facts first if missing)"]:::frame
    Frame -->|"First scope: spawn & retain refs<br/>Later scopes: reuse with confirmed updates"| P1["3. Proposer 1<br/>(read-only skeleton + rationale)"]:::proposer
    Frame --> P2["Proposer 2+<br/>(read-only skeleton + rationale)"]:::proposer
    P1 --> Review["4. Spec framer verifies & evaluates<br/>(facts → hidden rubric → signal)"]:::frame
    P2 --> Review
    Review -->|"Convergence or<br/>clear best base + clean grafts"| Mature["5a. Synthesize 1 mature proposal<br/>for calling workflow"]:::human
    Review -.->|"Genuine directional fork<br/>or missing constraint"| Fork["5b. Surface only the decision fork<br/>to human"]:::warn
    Fork -.-> Frame

    classDef frame fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
    classDef proposer fill:#f3e5f5,stroke:#7b1fa2,color:#4a148c
    classDef human fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20
    classDef warn fill:#fff3e0,stroke:#ef6c00,color:#e65100,stroke-dasharray: 5 3
```

## When to use and when to skip

- **Use** when a scope has meaningful design freedom, such as macro direction, state ownership, cross-boundary collaboration, concurrency, caching or sync, failure recovery, or new abstractions.
- **Skip** when confirmed constraints already fix the design, or when the scope is straightforward plumbing (such as simple field mapping, routine schema validation, or config wiring).
- **Explicit human skip:** Skip when the human explicitly asks to skip parallel proposals.
- **Not multi-designer sessions:** `parallel-design` runs read-only subagents behind the scenes. Preferences like "proceed sequentially in one session" or "start this group directly" do not mean skip it.
- **Missing facts are not a reason to skip:** Gather minimal factual grounding first (for example via a scout), then frame the brief and run parallel proposals.

## 1. Load the configured proposer roster

Read `${XDG_CONFIG_HOME:-$HOME/.config}/clarity-skills/parallel-design.yml`. Look up `harnesses.<active-harness>.proposers` for the active harness.

Each proposer entry declares an `id` and at least one harness-native dispatch field:
- `model`: harness-recognized model selector when the harness supports per-call model selection.
- `agent`: named subagent type when the harness dispatches by agent definition.

**Fail closed when unconfigured:** Stop if the file is missing, the active harness has no section, or fewer than 2 valid proposers are configured. Report the missing path and section to the human so they can configure it or skip parallel proposals. Never silently downgrade to default lower-tier workers or lightweight scouts.

## 2. Frame the brief and hidden rubric

Prepare two separate artifacts before dispatching:

1. **Shared proposal brief** (sent identically to every proposer):
   - State the problem goal, scope boundaries, and binding constraints or decisions. Proposers must not reopen confirmed decisions.
   - Provide relevant codebase paths and verified facts. Pass facts and constraints, not your own tentative solution.
   - On follow-up scopes, include newly confirmed upstream decisions and changed constraints since the previous round. Every reused proposer must align on the adopted basis.
   - Choose the exploration mode:
     - **Open exploration** (default): send every proposer the same brief so each explores naturally.
     - **Constrained fork:** when competing paradigms are already visible, assign one paradigm per proposer so each pushes it to its honest limit.
2. **Hidden evaluation rubric** (kept private by the spec framer):
   - Define 3–5 concrete criteria for this problem (for example, state ownership, concurrency risk, invariant fit, change surface, or evolvability).
   - Keep the rubric hidden so proposers design coherently instead of gaming a checklist.

## 3. Dispatch or reuse configured read-only proposers

- **First scope:** Dispatch every configured proposer in parallel in one batch. Pass each entry's `model` and/or `agent` verbatim.
- **First-scope prompt:** Pass [proposer-prompt.md](proposer-prompt.md) through the registered `parallel-design` skill as a prompt reference for each proposer to read directly (the spec framer does not need to read it), followed by the brief and any assigned paradigm. Retain each proposer's conversation reference by roster `id`.
- **Later scopes:** Reuse those existing proposers in parallel through their conversation channels. Do not repeat `proposer-prompt.md`. Send only newly confirmed upstream decisions, the new scope's brief, and any assigned paradigm.
- **Keep proposers independent:** Never pass one proposer's raw proposal to another. Never let proposers talk to each other. Never pass the hidden rubric.
- **Unavailable session:** If an earlier proposer session is unavailable (for example after resuming in a new session), spawn a fresh proposer for that roster entry with [proposer-prompt.md](proposer-prompt.md), the current confirmed basis, and the new brief.
- **Dispatch failure:** If a proposer is rejected or fails, report it honestly instead of substituting a lower-tier worker. Proceed only if at least 2 usable proposals remain; otherwise ask the human how to proceed.

## 4. Review and compare as the spec framer

Review the proposals yourself instead of delegating to a third reviewer. You hold the live conversation, confirmed intent, constraints, and factual context.

Read every proposal end to end before forming a preference:

1. **Verify hard facts first:** Check each claim against inspected code and confirmed constraints. Separate hard disqualifiers (broken constraints or nonexistent mechanisms) from valid tradeoffs.
2. **Score against the hidden rubric:** Compare proposals criterion by criterion instead of by holistic feel. Guard against style bias when a proposer shares your model family.
3. **Read the group signal:**
   - **Strong convergence:** Proposers independently reach the same core shape. Adopt it without artificial grafting.
   - **Complementary strengths:** Pick the cleanest **base** and graft at most 1–2 concrete ideas that fit cleanly. Never average incompatible architectures.
   - **Genuine divergence:** Competing valid directions depend on human priority, or an upstream boundary is underspecified. Surface that fork or missing constraint instead of guessing.

## 5. Synthesize a mature working direction (or surface a genuine fork)

Reduce human review burden. Do not turn every scope into an A/B grading exercise.

- **Default (convergence or clear best base):** Synthesize **one mature working direction** from the winning base and any clean grafts, and hold its concrete feasibility details internally to guide subsequent turns. Start the calling workflow's human conversation with the core direction and shape first—waiting for confirmation before unpacking individual tradeoffs or detailed specifications across turns. Briefly note key rejected alternatives only when they clarify a real tradeoff. Do not dump raw proposal tables or rubric scores unless asked.
- **Exception (genuine fork or missing constraint):** Surface only the specific fork or missing constraint to the human. Give concise options, tradeoffs, and a recommendation.

The calling workflow owns subsequent drafting, confirmation and file writes.
