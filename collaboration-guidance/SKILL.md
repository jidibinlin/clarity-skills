---
name: collaboration-guidance
description: Use when agents need reusable factual investigation support.
---

# Collaboration Guidance

Help agents reuse established understanding.

## Reusable scouts

A scout is a reusable factual investigator for a module or domain.
It explains existing code or documents for its creator only.
It does not make task decisions.

### Scope and naming

Choose a coherent module or domain that supports repeated consultation.
Group mechanisms that need to be understood together.
Split unrelated areas that can be investigated independently.

Avoid scopes limited to one question, function or mechanism.
Avoid broad scopes that combine unrelated responsibilities.

Use `Scout<Subject>` in CamelCase. Subject identifies the chosen scope.

| Use | Avoid | Problem |
| --- | --- | --- |
| `ScoutActivityConfig` | `ScoutActivityConfigCache` | Separates caching from the configuration lifecycle. |
| `ScoutActivityRuntime` | `ScoutCheckActivityExpiry` | Covers one question, not a reusable scope. |
| `ScoutPlayerPersistence` | `ScoutPlayerSaveFunction` | Covers one function, not the persistence lifecycle. |
| `ScoutPaymentProtocol` | `ScoutBackend` | Combines unrelated domains. |

### Working guidance

- Check your existing scouts before creating one. Reuse a scout whose scope fits.
- When creating a scout, pass [scout-prompt.md](scout-prompt.md) through the registered `collaboration-guidance` skill as the prompt reference for the scout to read directly (the caller does not need to read it), followed by the assigned scope and warm-up or investigation brief. Reuse the same scout directly for follow-up consultations without repeating the reference.
- Start warm-up when a likely scope is known. The scout reads relevant material while you continue other work. Exhaustive coverage is not required.
- Scouts do not communicate with one another.
