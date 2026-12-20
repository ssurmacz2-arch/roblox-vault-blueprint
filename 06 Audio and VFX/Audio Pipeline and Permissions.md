---
title: Audio Pipeline and Permissions
tags: [audio, assets, open-cloud, permissions]
evidence: measured
updated: 2026-12-21
---
# Audio Pipeline and Permissions

Goal: sounds that do not sound AI-generated or "default Roblox". Use real recorded one-shots (CC0 packs such as Kenney's), trim and convert them, upload them as your own assets.

## Pipeline
1. **Source:** CC0 packs (check each pack's license text; CC0 needs no credit but keep a `SOURCES.md` anyway).
2. **Pick and trim:** choose by file name and length; short UI sounds 0.05-0.4 s, rewards up to ~1.5 s. Listen before shipping: names lie.
3. **Convert:** `ffmpeg -i in.wav -ac 1 -ar 44100 -c:a libvorbis -q:a 4 out.ogg` (mono for one-shots, normalise loudness, trim silence).
4. **Upload:** Open Cloud Assets API `POST /assets/v1/assets` with `assetType: "Audio"`, then poll `GET /assets/v1/operations/{id}` until `done`. With the Studio MCP you can call it via `open_cloud_invoke` (needs scopes `asset:read`, `asset:write` granted in Assistant settings).
5. **Reference by id** in one table (`Sfx.luau`): `{ Click = 137582855665837, ... }`, never scattered in scripts.

## The permission trap (measured)
Symptom in game: `Failed to load sound rbxassetid://...: Requester does not have permission for Asset.`

Cause: the asset was uploaded by account A, but the game (universe) is owned by account B / a group. Audio is private by default; the place cannot use it.

Fix, any one of:
- Upload the audio **as the game owner** (or into the owner group) so it is usable by the experience.
- Grant the universe permission to use the asset (Creator Hub -> asset -> Permissions, or the Asset Permissions API `PATCH /asset-permissions-api/v1/assets/permissions`, needs scope `asset-permissions:write`).
- Check whether Studio plays it (Studio uses your logged-in account, so it can work in Studio and fail in the live game: always test in a published server).

## Playing sounds
- `Sound` still works and is not deprecated. For new systems with 3D audio use the Audio API (`AudioPlayer` -> `Wire` -> `AudioEmitter` / `AudioDeviceOutput`), see `09 Modern Roblox APIs.md`.
- One shared `Sfx.Play(name, pitch)` helper with random pitch ±5% prevents the "same sample over and over" feeling.
- Preload with `ContentProvider:PreloadAsync` for the first-seconds sounds.

## Common mistakes
- Trusting that an id works because it works in Studio.
- Louder-than-everything sounds: normalise, set `Volume` per category.
- Looping sounds that never stop on respawn.
