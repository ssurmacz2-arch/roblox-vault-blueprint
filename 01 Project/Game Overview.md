---
title: Game Overview (EXAMPLE - replace with your game)
tags: [project, design, example]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Game Overview

> This is a worked example of a filled-in overview for a fictional game. Delete the content, keep the headings. The agent reads this note first in every session, so keep it short and current.

## One sentence
**Void Thrower** is a throw-simulator: you throw a pet as far as possible into the void, earn cash from distance, and spend it on stronger launchers and bigger zones.

## Core loop (30 seconds)
1. Hold to charge the power meter, release to throw.
2. Pet flies, camera follows, distance converts to cash.
3. Spend cash on: launcher power, launcher skins, next zone.
4. Reach the zone's far wall, unlock the next zone, repeat.

## Target player
Ages 9-14, mostly mobile, plays in 10-15 minute sessions. UI must work with a thumb and a 6-inch screen.

## Monetization (planned)
- Game pass: 2x cash.
- Developer product: instant cash pack.
- Paid random items (crates) need odds shown and a PolicyService check, see `09 Modern Roblox APIs.md`.

## Tech stack
- Rojo 7.x, code in `src/shared`, `src/server`, `src/client` (see `02 Luau Scripting/Rojo Workflow.md`).
- All tunable numbers live in one `Config` module.
- Player data: ProfileStore (see `04 Data and Economy/DataStore Rules.md`).

## Zones (example data)
| # | Name | Unlock cost | Notes |
|---|---|---|---|
| 1 | Meadow | 0 | Tutorial zone, wide walls |
| 2 | Desert | 500 | First zone with a hazard |
| 3 | Twilight Frost | 5,000 | Slippery floor, needs power 3+ |

## Non-goals (things we will not build now)
Trading, PvP, voice chat, custom avatar clothing.

## Current focus
See `01 Project/Backlog.md`.
