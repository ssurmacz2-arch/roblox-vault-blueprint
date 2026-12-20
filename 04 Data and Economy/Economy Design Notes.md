---
title: Economy Design Notes
tags: [economy, progression, pricing, design]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Economy Design Notes

Use skill `roblox-economy` to design or review a full economy (it interviews you first and avoids hardcoded numbers). These notes are the short version.

## The shape of progression
- **Income** grows with upgrades (power, multipliers, rebirths).
- **Costs** should grow a little **faster** than income, otherwise the game feels like a straight line and players stop caring about the next purchase.
- A common pattern: cost = `base * growth ^ level` with `growth` between roughly 1.15 and 1.5, and income growing roughly linearly or slower. A linear cost vs a linear income feels flat; exponential cost vs linear income makes early levels fast and late levels slow, which is what most simulators want. Tune with a spreadsheet or a script, not by feel.

```lua
-- pure function, easy to test outside Studio
local function priceFor(level: number, base: number, growth: number): number
	return math.floor(base * growth ^ level)
end
-- how long does a level take?
local function secondsToAfford(level, incomePerSecond)
	return priceFor(level, 100, 1.35) / incomePerSecond
end
```

## Targets to decide up front (write them in your Game Overview)
- Time to first purchase: seconds, not minutes.
- Time between purchases in minute 10, hour 1, hour 5.
- What is a sink (something that removes currency permanently) at each stage? Without sinks, currency inflates.

## Common mistakes
- Hardcoding prices in scripts (use `Config`).
- Multipliers that stack multiplicatively with no cap: two 3x boosts become 9x and break the curve.
- Rarity odds shown nowhere. For paid random items, odds must be visible, see `09 Modern Roblox APIs.md`.
- Tuning only with your own max-level account.

## How to test an economy cheaply
1. Put prices, income and rarity in `Config`.
2. Write a function that simulates N minutes of play with a simple player model.
3. Print the table of "level -> minutes needed" and read it like a graph.
4. Change one number at a time.

evidence: general design advice, not measured in a specific game here. Replace with your measured curves.
