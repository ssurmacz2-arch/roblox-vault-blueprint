---
title: Luau Pitfalls (problem, cause, fix)
tags: [luau, pitfalls, ui, datastore]
evidence: measured
updated: 2026-12-21
---
# Luau Pitfalls

Format: **symptom -> cause -> fix**. Add yours at the bottom; this is the note the agent reads most.

## Module alias shadowed by a local variable
- **Symptom:** error appears only later, e.g. inside a `RenderStepped` callback, as `attempt to index number with 'X'`.
- **Cause:** `local T = Ui.Theme` at the top, then `local T = tick() - start` inside a function overrides the alias in that scope.
- **Fix:** never name a local like a module alias. Use `Theme` for the alias and `elapsed` for the number. A linter (see skill `roblox-debugging`) catches this.

## UIScale on a ScreenGui
- **Symptom:** UI built with `Scale` sizes looks too big or too small after adding `UIScale`; `AbsoluteSize` of the root is larger than the screen.
- **Cause:** `UIScale` scales children, including children sized in percent of the parent.
- **Fix:** make the root frame `Size = UDim2.fromScale(1 / scale, 1 / scale)`. A root `AbsoluteSize` bigger than the screen is then normal, not a bug.

## DataStore in an unpublished place
- **Symptom:** `You must publish this place to the web to access DataStore.`
- **Cause:** the place has never been published, or Studio API access is off.
- **Fix:** wrap `DataStoreService:GetDataStore(...)` in `pcall`, let the game run without saving, and test saving only after publishing and enabling "Enable Studio Access to API Services". Never write to a key before the load for that player succeeded, or an empty profile overwrites real progress. See `04 Data and Economy/DataStore Rules.md`.

## R15 joints in custom animation code
- **Symptom:** a script that moves `Motor6D.C0` does nothing on new avatars.
- **Cause:** new avatars may use `AnimationConstraint` instead of `Motor6D`.
- **Fix:** detect by the part: check whether the joint is a `Motor6D` (`Part1`) or an `AnimationConstraint` (`Attachment1.Parent`). Prefer playing animations over editing joints. See `09 Modern Roblox APIs.md`.

## Tuning numbers scattered across scripts
- **Symptom:** changing a price needs edits in four files; client and server disagree.
- **Cause:** numbers hardcoded where used.
- **Fix:** one `Config` module in `src/shared`. Keep pure logic (price curves, rarity rolls) in a function that does not touch Instances, so one script can test it. Example shape:

```lua
-- src/shared/Config.luau
local Config = {}
Config.Items = {
	launcher_1 = { price = 100, power = 1 },
	launcher_2 = { price = 450, power = 2 },
}
function Config.PriceFor(level: number): number
	return math.floor(100 * 1.35 ^ level) -- gentle exponential, see Economy Design Notes
end
return Config
```

## Edit-mode `require` returns old code
- **Symptom:** you changed a module, a test in Edit mode still sees the old behavior.
- **Cause:** `require` caches the module for the session.
- **Fix:** test on a clone: `local c = game.ReplicatedStorage.Shared:Clone(); c.Parent = workspace; require(c.Config)`. See `07 Debugging and Testing/Testing with Studio MCP.md`.

## Windows tooling: Polish/accented text broken in scripts
- **Symptom:** `ł` or `ą` turn into garbage after a script wrote the file.
- **Cause:** shell here-doc piped to Python uses the console code page.
- **Fix:** write files with an editor tool, or set `PYTHONUTF8=1` and pass the path to a script file.
