---
name: parallel-design
description: Run independent parallel design proposals from user-configured peer-tier proposers, then review and compare them as the spec framer before human selection.
---

# Parallel Design

Generate independent, read-only design proposals in parallel to break single-model anchoring, then review and compare them as the spec framer so the human can select a base direction and any ideas worth grafting.

```mermaid
flowchart TD
    Config["1. Load proposer roster<br/>(parallel-design.yml → active harness)"]:::frame -->|"Missing or < 2 proposers"| Stop["Stop & report missing config<br/>(never silently downgrade)"]:::warn
    Config -->|"2+ peer-tier proposers"| Frame["2. Frame brief & hidden rubric<br/>(spec framer)"]:::frame
    Frame --> P1["3. Proposer 1<br/>(read-only skeleton + rationale)"]:::proposer
    Frame --> P2["Proposer 2+<br/>(read-only skeleton + rationale)"]:::proposer
    P1 --> Review["4. Spec framer reviews proposals<br/>(verify facts → score rubric → read signal)"]:::frame
    P2 --> Review
    Review -->|"Convergence or<br/>complementary strengths"| Present["5. Present comparison to human<br/>(recommended base + 1-2 grafts)"]:::human
    Review -.->|"Wild divergence<br/>(underspecified boundary)"| Clarify["Surface missing constraints<br/>to human"]:::warn
    Clarify -.-> Frame

    classDef frame fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
    classDef proposer fill:#f3e5f5,stroke:#7b1fa2,color:#4a148c
    classDef human fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20
    classDef warn fill:#fff3e0,stroke:#ef6c00,color:#e65100,stroke-dasharray: 5 3
```

## When to use and when to skip

- **Use** when a bounded design problem has meaningful architectural or behavioral degrees of freedom—such as state ownership, cross-boundary collaboration, concurrency or consistency semantics, caching or synchronization, lifecycle recovery, or new abstractions.
- **Skip** when established constraints already determine the design uniquely (for example, straightforward field mapping or config plumbing) or when the human asks to skip.

## 1. Load the configured proposer roster

Read the user's proposer configuration from `${XDG_CONFIG_HOME:-$HOME/.config}/clarity-skills/parallel-design.yml` and look up `harnesses.<active-harness>.proposers` for the harness currently running this session.

Each proposer entry declares an `id` and at least one harness-native dispatch field:
- `model`: harness-recognized model selector when the harness supports per-call model selection.
- `agent`: named subagent type when the harness dispatches by agent definition.

**Fail closed when unconfigured:** If the file is missing, the active harness has no section, or fewer than 2 valid peer-tier proposers are configured, stop and report the missing configuration path and section to the human. Let the human decide whether to configure it first or skip parallel proposals for this scope. Never silently downgrade proposals to default lower-tier workers or lightweight scouts.

## 2. Frame the brief and hidden rubric

As the spec framer, prepare two separate artifacts before dispatching:

1. **Shared proposal brief** (sent identically to every proposer):
   - The problem goal, scope boundaries, and established constraints or governing decisions (which proposers must not reopen).
   - Relevant codebase paths and verified factual findings—pass facts and constraints, not your own tentative solution.
   - Choose the exploration mode:
     - **Open exploration** (default): every proposer receives the same brief so clean contexts and distinct models explore naturally.
     - **Constrained fork:** when competing paradigms are already visible, assign each configured proposer one paradigm to push to its honest limit so real tradeoffs and failure modes surface instead of safe compromises.
2. **Hidden evaluation rubric** (kept by the spec framer; do not send to proposers):
   - Define 3–5 concrete criteria that matter most for this specific problem (such as single state ownership, concurrency or blocking risk, fit with existing invariants, change surface, or future evolvability).
   - Keeping the rubric hidden prevents proposers from optimizing superficially for a checklist instead of designing coherently.

## 3. Dispatch configured read-only proposers

- Dispatch every configured proposer from `harnesses.<active-harness>.proposers` in parallel in one batch, passing each entry's configured `model` and/or `agent` exactly as declared.
- **Model parity stays scoped to proposers:** Only the proposers themselves use the configured peer-tier roster. If a proposer spawns factual scouts, those scouts keep their normal lightweight defaults.
- **Read-only skeleton output:** Proposers inspect the codebase directly, never edit repository or specification files, and return a concise **proposal skeleton**:
  1. Component/object topology and state ownership.
  2. Core data shapes and boundary contracts.
  3. Normal, concurrency and consequential failure paths.
  4. Tradeoff rationale: alternatives considered and rejected, key assumptions, and the biggest remaining risk.
- If a proposer is rejected by the harness or fails to return a usable proposal, report the failure honestly rather than silently substituting a lower-tier default worker. Proceed only if at least 2 usable proposals remain (or ask the human how to proceed when fewer remain).

## 4. Review and compare as the spec framer

Review the proposals yourself rather than outsourcing judgment to a detached third reviewer—you hold the live human conversation, confirmed intent, established constraints and factual investigation context.

Read every proposal end to end before forming a preference:

1. **Verify hard facts first:** Check each proposal's claims against inspected code and established constraints. Separate **hard disqualifiers** (violating confirmed constraints or relying on nonexistent codebase mechanisms) from legitimate **tradeoffs**.
2. **Score criterion by criterion against your hidden rubric:** Compare every proposal on each rubric criterion instead of holistic feel, actively guarding against style bias if a proposer shares your model family.
3. **Read the group signal:**
   - **Strong convergence:** Proposers independently arrive at the same core shape. Report the consensus and proceed without artificial grafting.
   - **Complementary strengths:** Pick one cleanest, most evolvable **base**, and identify at most 1–2 concrete ideas from other proposals worth grafting cleanly into that base. Never mechanically average incompatible architectures.
   - **Wild divergence:** Usually indicates the problem boundary or an upstream premise is still underspecified. Surface the missing constraint to the human instead of forcing a pick.

## 5. Present to the human for selection

Present the review transparently so the human makes the directional call:

- The rubric criteria used and the group signal (convergence, complementary strengths, or divergence).
- A side-by-side comparison table of the proposals (core shape, key strengths, verified hard issues or risks, and notable rejected alternatives).
- Your recommended base, any 1–2 specific graft candidates and why they fit cleanly, plus any open constraints surfaced by divergence.

Stop after handing the human a clear directional choice; the calling workflow owns subsequent drafting, confirmation and file writes.
