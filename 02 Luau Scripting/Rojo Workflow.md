---
title: Rojo Workflow
tags: [rojo, tooling, workflow]
evidence: measured
updated: 2026-12-21
---
# Rojo Workflow

## One-time setup
1. Install tools with `rokit install` (pins versions in `rokit.toml`; this vault's example project used Rojo 7.7.1).
2. Install the Rojo plugin in Studio.

## Daily use
1. `rojo serve` in the project folder. With several games open, give each its own port: `rojo serve --port 34873`.
2. In Studio: Rojo plugin -> Connect. Saved file changes show up in Studio in about 3 seconds.
3. No server wanted? `rojo build -o Game.rbxl`, then open the file.

## File naming
| File | Becomes |
|---|---|
| `Thing.server.luau` | Script (runs on server) |
| `Thing.client.luau` | LocalScript |
| `Thing.luau` | ModuleScript |

## Layout
```
src/
  shared/   -> ReplicatedStorage (Config, pure logic, Remotes definition)
  server/   -> ServerScriptService
  client/   -> StarterPlayer.StarterPlayerScripts
default.project.json
rokit.toml
```

## Git
Commit `src/`, `default.project.json`, `rokit.toml`. Ignore `*.rbxl`, `*.rbxl.lock`, `*.rbxlx.lock`.

## Gotchas
- Rojo does not own Workspace content you built in Studio. Only one person edits the map file at a time.
- If `rojo serve` dies (memory pressure kills big processes), Studio keeps the last synced code. Restart it before assuming your change is live.
- Do not create scripts directly in Studio for code that should be in git; they will be overwritten or duplicated on next sync.
