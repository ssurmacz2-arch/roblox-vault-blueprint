---
title: DataStore Rules
tags: [datastore, data, profilestore, saving]
evidence: rule-of-thumb
updated: 2026-12-21
---
# DataStore Rules

Players leave if they lose progress once. For the full build or a review, run skill `roblox-datastore` (ProfileStore with session locking). Numeric limits (request budgets, value size) change: confirm in the official docs before you design around a number. See `Open Questions.md`.

## Rules
1. **Use a proven wrapper (ProfileStore)** instead of raw `SetAsync`. It gives session locking (one server owns a player's data at a time), autosave, and `Reconcile` (adds new default fields to old saves).
2. **Key by `UserId`**, never by name or a random id: `"Player_" .. player.UserId`. Names change; this also makes deleting a player's data on request possible.
3. **Never write before a successful load.** If the load failed, kick the player or run them in a no-save mode. An empty default profile must never overwrite a real one.
4. **Wrap every call in `pcall`** and retry with a growing delay. Budget limits and outages are normal.
5. **Save on leave and on shutdown:** `Players.PlayerRemoving` and `game:BindToClose`. In `BindToClose`, wait until all saves finish, but know the server has only a short window to close.
6. **Change data only on the server**, and change it in one non-yielding block (see `03 Architecture and Networking/Server Authority and Remotes.md`).
7. **Version your data shape.** Add `Version = 1`; write a migration when the shape changes. Never rename a field without migrating.
8. **Purchases:** grant inside `MarketplaceService.ProcessReceipt`, return `PurchaseGranted` only after the data is saved or safely recorded. A receipt can arrive twice: store the `PurchaseId` and ignore repeats.
9. **Studio testing:** the place must be published and "Enable Studio Access to API Services" on, otherwise you get `You must publish this place to the web to access DataStore`. Wrap `GetDataStore` in `pcall` so the game still runs unpublished (see `02 Luau Scripting/Luau Pitfalls.md`).

## Default profile example

```lua
local DEFAULT = {
	Version = 1,
	Cash = 0,
	Gems = 0,
	Owned = {},         -- [itemId] = true
	ZoneUnlocked = 1,
	ClaimedCodes = {},  -- [code] = true
}
```

## Common mistakes
- Saving every second (budget) or only on leave (crash loses the session). Autosave every 1-5 minutes plus on leave.
- Storing Instances or functions (not serialisable) or tables with mixed keys.
- Forgetting that two servers can hold the same player briefly during teleport; this is what session locking prevents.
- Using `SetAsync` for counters: two servers overwrite each other. Use `UpdateAsync` (see `04 Data and Economy/Limited-Slot Codes.md`).

## Checklist
- [ ] ProfileStore (or equivalent) with session lock
- [ ] Key = UserId
- [ ] No write before load
- [ ] BindToClose handled
- [ ] Receipts idempotent
- [ ] Data version + Reconcile
