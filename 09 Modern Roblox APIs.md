---
title: Modern Roblox APIs (use these, not the old ones)
tags: [api, best-practices, modern]
evidence: roblox-docs
updated: 2026-12-21
---
# Modern Roblox APIs

Source: Roblox's own "best practices" feed available through the Studio MCP (`get_best_practices`), snapshot **2026-12-15**. This list changes: re-run the tool and update this note. Evidence label: `roblox-docs`.

| Area | Use | Instead of |
|---|---|---|
| Audio | `AudioPlayer` (set `Asset`) -> `Wire` -> `AudioDeviceOutput` (2D) / `AudioEmitter` (3D) + `AudioListener`; set `SoundService.DefaultListenerLocation` | `Sound`, `SoundGroup`, `SoundEffect` (still work, no acoustic simulation) |
| Input | Input Action System: `InputContext`, `InputAction` | `ContextActionService:BindAction()`, `UserInputService.InputBegan` for gameplay actions |
| Input / UI device | `UserInputService.PreferredInput` | `TouchEnabled` checks, `LastInputType` UI switching |
| Anti-cheat architecture | Server Authority (server-run game, client prediction) | `SetNetworkOwner()` as anti-cheat, server-side speed/teleport checks |
| Player load | `Player.Presence` and pre-roll ads (wait for players to load before rounds/tutorials) | starting rounds on `PlayerAdded` |
| Movement | Character Controller Library (Luau abilities) | `Humanoid.WalkSpeed`/`JumpPower` tweaks, `ChangeState` hacks |
| Avatar joints | `AnimationConstraint` joints | `Motor6D` C0/C1 edits, `IsA("Motor6D")` checks |
| Animation blending | Animation Graphs (`AnimationTrack:SetParameter`) | blending with `AdjustWeight`, editing `Animate` |
| Player text | `TextService` filtering for signs, pet names | unfiltered text |
| Paid random items | `PolicyService` check + visible odds in % | paid eggs without a policy check |
| Data keys | `UserId` in keys (automated right-to-be-forgotten) | keys from names/random ids, one key for many players |
| Leaderboards | `OrderedDataStore` for friends/global | custom boards, per-friend `GetAsync` |
| Party | `Player.PartyId`, `SocialService` | deprecated `TeleportPartyAsync`, friend-list grouping |
| Procedural content | `ProceduralModel` | one-off part-placing loops |
| Terrain | `Terrain:SetMaterialSlot` (custom materials) | `MaterialService:SetBaseMaterialOverride()` for one area |
| Camera | Orthographic camera for 2D / isometric / top-down | FieldOfView 1 with the camera far away |
| Distant models | SLIM distant models and avatars | `Enum.ModelLevelOfDetail.StreamingMesh` |

## How to use this note
- Before an agent writes code that touches one of these areas, it reads the row, then the linked Roblox doc page.
- Do not rewrite working legacy code just because a row exists; use the new API for **new** systems unless asked.
- Details (parameters, limits) are **not** copied here on purpose: read the docs page; see `Open Questions.md`.
