---
title: Limited-Slot Redeem Codes ("first 100 players")
tags: [datastore, codes, rewards, live-ops]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Limited-Slot Redeem Codes

Use case: a launch code that gives a reward to the first N players and expires on a date. Design used in an example game; the claim logic could not be tested in an unpublished Studio place (DataStore needs a published place and API access), so test it after publishing.

## Design
- `Config.Codes["LAUNCH"] = { Gems = 50, Until = 1798416000, Limit = 100 }` (`Until` is a Unix timestamp in UTC).
- Per-player: `profile.ClaimedCodes[code]` blocks claiming the same code twice.
- Global: a DataStore key holds how many slots are taken; increment it atomically with `UpdateAsync`.

## Server code

```lua
local DataStoreService = game:GetService("DataStoreService")
local claims = DataStoreService:GetDataStore("CodeClaims")

-- returns "ok" | "sold_out" | "expired" | "error"
local function takeSlot(code: string, limit: number, untilTs: number): string
	if os.time() >= untilTs then return "expired" end
	local result = "error"
	local ok = pcall(function()
		claims:UpdateAsync(code, function(old)
			local n = old or 0
			if n >= limit then
				result = "sold_out"
				return nil -- cancel the write
			end
			result = "ok"
			return n + 1
		end)
	end)
	return ok and result or "error"
end
```

## Order of operations in the handler
1. Validate that the code string is a known key of `Config.Codes`.
2. Check `profile.ClaimedCodes[code]` (already claimed -> stop).
3. Check expiry.
4. `takeSlot` (only now consume a global slot).
5. Grant the reward and mark `ClaimedCodes[code] = true` in the same non-yielding block; save the profile.

## Known limits
- If the server crashes between step 4 and 5, a slot is spent and the player gets nothing. For a promo this is acceptable; for paid rewards it is not.
- `UpdateAsync` callback can run more than once; do not put side effects in it other than setting a local result.
- Name the store with a version (`CodeClaims`, `CodeClaims_v2`) so you can reset a campaign.
