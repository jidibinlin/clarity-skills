---
name: editorial-check
description: Run a fresh behind-the-scenes editorial subagent to check document drafts or repair patches against caller-supplied standards and prompts until Clean.
---

# Editorial Check

Run an independent, behind-the-scenes editorial check before presenting a complete document draft or repair patch to the human.

This skill defines only the editorial-check loop and role boundaries. The calling workflow owns the content standards, any domain-specific check prompt, all draft revisions and human handoffs.

```mermaid
flowchart TD
    In["1. Caller supplies inputs<br/>(draft/patch + standard/prompt + scope)"]:::caller --> Spawn["2. Start fresh general-purpose subagent<br/>(not code reviewer / not scout)"]:::caller
    Spawn --> Check["3. Editorial check<br/>(reads supplied prompt/standard on turn 1;<br/>reports findings only)"]:::checker
    Check -->|"Reshape needed"| Reshape["4. Author reshapes draft<br/>(preserve essential constraints)"]:::caller
    Reshape -->|"Same subagent re-scans<br/>entire updated draft"| Check
    Check -->|"Clean"| Present["5. Present draft to human"]:::human
    Present -.->|"Substantive human revisions<br/>before writing"| Check

    classDef caller fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
    classDef checker fill:#f3e5f5,stroke:#7b1fa2,color:#4a148c
    classDef human fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20
```

## 1. Supply inputs from the calling workflow

Pass the following to the editorial subagent:

- **Draft or repair patch:** the complete text, tables and diagrams to evaluate.
- **Check prompt and/or authoring standard:** references to the caller-owned editorial prompt and/or governing standard (resolved through their registered skill owners; the caller does not need to read a subagent-only prompt).
- **Stage and scope context (optional):** a brief note on what stage or document scope the draft belongs to.

## 2. Dispatch a fresh general-purpose subagent per stage

- Start a **fresh general-purpose subagent** for each draft stage so prior drafts do not pollute the check. Never use a code reviewer or codebase scout.
- Enforce strict editorial boundaries: the subagent judges only the supplied draft against the supplied prompt and standards. It never rewrites the draft, edits files, inspects the codebase or acts as a correctness reviewer.
- Retain the subagent's conversation reference for follow-up re-checks of this draft.

## 3. Reshape yourself and loop until Clean

- The subagent returns either **Clean** or **Reshape needed** with concrete locations, violated criteria from the supplied standards, and structural reshape directions.
- Reshape flagged issues yourself while preserving essential invariants, constraints and boundaries. Follow the supplied standards (and the registered `diagramming` skill when updating or adding diagrams).
- Return the updated draft to that same subagent (without repeating the check prompt) and repeat until it returns **Clean**.
- On every follow-up turn, the subagent must verify prior findings without accepting superficial word swaps or container shifts, and re-scan the **entire updated draft** with fresh reader eyes to catch newly introduced or previously missed issues.
- Present the draft to the human only after **Clean**.

## 4. Re-check after substantive human revisions

If human feedback leads to substantive revisions before writing, run the revised draft through that same subagent until **Clean** before final confirmation.
