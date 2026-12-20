---
title: "ADR-0001: Rojo and folder layout"
tags: [decision, rojo, architecture]
evidence: measured
status: accepted
updated: 2026-12-21
---
# ADR-0001: Rojo and folder layout

## Context
Scripts edited inside Studio are hard to review, diff and hand to an AI agent. We want code in plain files under git.

## Decision
Use Rojo. Code lives in `src/shared`, `src/server`, `src/client`; `default.project.json` maps them to ReplicatedStorage, ServerScriptService and StarterPlayerScripts. Workspace content (maps, models) stays in the `.rbxl` place file, which is not committed.

## Consequences
- Agent edits files directly; Studio shows the change in a few seconds while `rojo serve` runs.
- Two people editing the same map in the `.rbxl` still conflict. Only one person edits the map at a time.
- Each game runs Rojo on its own port when several are open.
- If the machine runs low on memory, the Rojo process may be killed by the system; Studio keeps the last synced state. Restart it, do not assume files are live.

## Alternatives rejected
- Edit everything in Studio: no diffs, no review.
- Team Create only: no code history an agent can read.

See `02 Luau Scripting/Rojo Workflow.md` for commands.
