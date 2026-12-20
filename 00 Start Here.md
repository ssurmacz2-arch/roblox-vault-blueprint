---
title: Start Here
tags: [index, onboarding]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Start Here

This vault is the memory of one Roblox game project. Your AI agent reads it before it writes code, and writes back to it when it learns something. The notes here are examples: keep the structure, replace the content with your own game.

## Map

| Folder | What lives there | Open it when |
|---|---|---|
| `01 Project/` | Game overview, backlog, decisions (ADRs) | Starting a session, or arguing about "why did we do it like this" |
| `02 Luau Scripting/` | Pitfalls, Rojo workflow | Before writing any script |
| `03 Architecture and Networking/` | Server authority, remotes | Adding a RemoteEvent / RemoteFunction |
| `04 Data and Economy/` | DataStore rules, economy design, limited codes | Saving data, prices, rewards |
| `05 UI/` | UI layout patterns | Building a HUD or shop |
| `06 Audio and VFX/` | Audio pipeline, game-feel checklist | Sounds, particles, camera shake |
| `07 Debugging and Testing/` | Debugging method, Studio MCP testing, bug log | Something is broken, or before you call a feature done |
| `08 Shipping and Growth/` | Launch checklist | Before publishing or updating a live game |
| `09 Modern Roblox APIs.md` | New Roblox systems to prefer over old ones | Before picking an API for audio, input, movement |
| `Open Questions.md` | Facts we are not sure about | Before trusting a number |
| `Glossary.md` | Short definitions | A term is unclear |
| `_Templates/` | Note, ADR, bug, system spec, handoff | Creating a new note |

## How a session goes

1. Agent greps `VAULT_INDEX.md` for the task's API names and topics, reads the 2-3 best notes (skill `roblox-vault-research` does this automatically).
2. Agent does the work.
3. If something non-obvious was learned (a bug cause, a decision, a measured number), the agent writes it down with a template and adds a line to `VAULT_INDEX.md`.
4. End of session: a handoff note in `01 Project/` so the next session starts with context, not guesses.

## Evidence labels

Every note has `evidence:` in its front matter:

- `roblox-docs`: taken from official Roblox material (check the date).
- `measured`: observed in a real game of ours. True for that game, maybe not for yours.
- `rule-of-thumb`: sensible advice, not a guaranteed fact.
- `unverified`: do not rely on it.

Rule: never promote a note's label. If you verify something, change the label and write the source and the date.
