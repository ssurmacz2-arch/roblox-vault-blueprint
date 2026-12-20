---
title: Bug Log
tags: [bugs, lessons]
evidence: measured
updated: 2026-12-21
---
# Bug Log

Newest first. Format: **Symptom -> Cause -> Fix -> Dead ends.** The agent reads this before touching related code.

## Tutorial step 1 completes by itself
- **Symptom:** new players skip tutorial step 1 immediately.
- **Cause:** the step was credited when *any* script set the camera to `Scriptable` (a cutscene did it on spawn).
- **Fix:** credit the step only on an explicit signal: the server fires `ShotFlight` when the player actually throws. Calm the camera for 0.8 s before the next step.
- **Dead ends:** adding a `task.wait` delay (hid the bug, did not fix it).
- **Also:** skip the "buy upgrade" step if the player cannot afford it, or the tutorial blocks.

## `attempt to index number with 'X'` inside RenderStepped
- **Cause:** local `T` (a number) shadowed the module alias `T`.
- **Fix:** rename; run a linter. See `02 Luau Scripting/Luau Pitfalls.md`.

## Sounds silent in the live game, fine in Studio
- **Cause:** assets uploaded by another account; universe lacked permission.
- **Fix:** see `06 Audio and VFX/Audio Pipeline and Permissions.md`.

## DataStore error in an unpublished place
- **Cause:** the place was never published / API access off.
- **Fix:** `pcall` around `GetDataStore`, test saves after publishing.

## Rojo stopped syncing
- **Cause:** the process was killed by memory pressure; Studio looked fine but showed old code.
- **Fix:** check the process, restart `rojo serve`, reconnect the plugin.

## Wall gap suspected, not reproducible
- **Symptom:** player report of a gap in a zone wall.
- **Method:** 1300+ raycasts across the wall showed no gap.
- **Outcome:** parked until the reporter sends a screenshot or position. Do not "fix" what you cannot see.
