---
title: Server Authority and Remotes
tags: [networking, security, remotes, anti-exploit]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Server Authority and Remotes

Principle: **the client asks, the server decides.** For Roblox's own server-authority system (client prediction with a server-run game) see `09 Modern Roblox APIs.md`; this note covers the classic RemoteEvent/RemoteFunction approach that most games still use. For a full review, run skill `roblox-secure-remotes`.

## Rules
1. Never trust a value from a client: not a price, damage, distance, position, cooldown, or item id.
2. Validate **type**, **range**, **existence** and **rate** at the top of every handler, before any work.
3. Send intents, not results. Bad: `GiveCash:FireServer(500)`. Good: `Throw:FireServer()` and the server computes cash.
4. Keep a cooldown per player on the server (`os.clock()`), clear it in `PlayerRemoving`.
5. Do not expose a remote you can replace with server logic (e.g. server detects the touch itself).
6. `UnreliableRemoteEvent` only for data you can lose (cosmetic updates), never for purchases or rewards.

## Example: purchase handler

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Config = require(ReplicatedStorage.Shared.Config)
local Data = require(script.Parent.PlayerData) -- your ProfileStore wrapper

local buy: RemoteFunction = ReplicatedStorage.Remotes.Buy
local lastCall: { [Player]: number } = {}

buy.OnServerInvoke = function(player: Player, itemId: unknown)
	if typeof(itemId) ~= "string" then return false, "bad_args" end
	local item = Config.Items[itemId]
	if not item then return false, "unknown_item" end

	local now = os.clock()
	if now - (lastCall[player] or 0) < 0.25 then return false, "too_fast" end
	lastCall[player] = now

	local profile = Data.Get(player)
	if not profile then return false, "not_loaded" end
	if profile.Cash < item.price then return false, "cannot_afford" end
	if profile.Owned[itemId] then return false, "already_owned" end

	profile.Cash -= item.price      -- all three changes happen together, no yield between them
	profile.Owned[itemId] = true
	return true
end

Players.PlayerRemoving:Connect(function(p) lastCall[p] = nil end)
```

## Common mistakes
- Checking the price on the client only (the UI greys the button, the server never checks).
- Yielding (a DataStore call, `task.wait`) between the affordability check and the deduction: two fast calls both pass the check. Check and change in the same non-yielding block.
- Using the argument as a table key without checking it is a string or a known id.
- `RemoteFunction` invoked from server to client: a malicious client can hang it forever. Do not do it.

## Checklist before shipping a remote
- [ ] Types checked
- [ ] Ranges / known ids checked
- [ ] Rate limited per player
- [ ] Result computed from server state
- [ ] Per-player state cleaned in `PlayerRemoving`
