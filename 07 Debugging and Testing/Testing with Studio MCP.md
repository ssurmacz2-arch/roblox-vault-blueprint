---
title: Testing with the Studio MCP
tags: [testing, studio, mcp, playtest]
evidence: measured
updated: 2026-12-21
---
# Testing with the Studio MCP

If your AI agent has the Roblox Studio MCP, it can run the game and check results. These details were learned the hard way.

## Setup flow
1. `list_roblox_studios` -> take the `studio_id` of the right place. Every call needs it.
2. Make code reach Studio (Rojo connected, see `02 Luau Scripting/Rojo Workflow.md`) or edit with `multi_edit`.
3. `start_stop_play` with `is_start: true`, wait a few seconds, then use Client/Server datamodels.

## Tool notes
- `execute_luau` needs `datamodel_type` (`Edit`, `Client`, `Server`) and **`return`** a value to see output (not just `print`). Timeouts are in seconds.
- `firesignal` is not available. To trigger a button, use `user_mouse_input`: first `moveTo` with `instance_path` (e.g. `LocalPlayer.PlayerGui.Shop.Buy`), then `mouseButtonDown`/`Up`, so the real input path runs.
- Client modules live under `Players.LocalPlayer.PlayerScripts.<Folder>`; `require` them there to get the **same** instance the game uses. Requiring a copy elsewhere gives a second instance with separate state.
- Server-side edits to `Config` via `execute_luau` may not reach the game's own module instance. To test a short timer, change the file, let Rojo sync, restart play.
- `screen_capture` in `Client` during Play may render only HUD without the 3D world. If you need to verify visuals, ask for a screenshot or read positions/properties instead.
- `get_console_output` after the action to catch errors you did not see.

## What to test
- The real path: click the real button, then read the state (`Cash`, `Owned`) from the data module.
- Edge cases: no money, double click, click during an animation, rejoin.
- After a timer-shortening test, **restore** the original values.

## Known problems
- If the proxy complains that `_meta` is missing on a tool call, retry; if repeated, restart the MCP server.
- Studio can be killed by memory pressure when Rojo, Studio and a browser run together; check `rojo serve` is still alive before blaming your code.
