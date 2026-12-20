---
title: "ADR-0002: The server owns currency and all rewards"
tags: [decision, security, economy, networking]
evidence: rule-of-thumb
status: accepted
updated: 2026-12-21
---
# ADR-0002: The server owns currency and all rewards

## Context
Any value the client sends can be forged by an exploiter. If the client says "I earned 1,000,000 cash", we must not believe it.

## Decision
- Currency, inventory, unlocks and rewards are changed only by server code.
- Clients send **intents** ("I want to buy item X", "I released the throw"), never results ("give me 500 cash").
- The server re-derives the result from its own state and `Config`: price from `Config.Items[id]`, distance from the server-side simulation or position, cooldown from a server timestamp.
- Every remote handler validates type, range and rate before using any argument.

## Consequences
- Slightly more server code and one more round trip, so client UI shows a pending state until the server confirms.
- Cheating becomes hard instead of trivial. Not impossible: validate physics-driven rewards against what the server could actually observe.

## Related
`03 Architecture and Networking/Server Authority and Remotes.md`, skill `roblox-secure-remotes`, skill `roblox-economy`.
