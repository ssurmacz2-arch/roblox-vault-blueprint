---
title: System - <name>
tags: [system, spec]
evidence: rule-of-thumb
updated: YYYY-MM-DD
---
# System - <name>

- **Goal (player-facing):** one sentence
- **Owner script(s):** server `src/server/...`, client `src/client/...`, shared `src/shared/...`
- **Data it reads / writes:** fields in the player profile
- **Remotes:** name, direction, arguments, what the server validates
- **Config keys:** where tuning numbers live
- **Failure cases:** no money, double click, player leaves mid-action, data not loaded
- **Test plan:** the steps a player takes, and what to read afterwards
- **Open questions:** link to `Open Questions.md`
