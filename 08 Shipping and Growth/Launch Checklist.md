---
title: Launch Checklist
tags: [launch, publishing, monetization, growth]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Launch Checklist

## Before publishing
- [ ] Saving works in a **published** server (join, earn, leave, rejoin)
- [ ] All remotes validated (skill `roblox-secure-remotes`)
- [ ] Tutorial completes on a fresh account
- [ ] Tested on a phone-size viewport and on a low-end device
- [ ] No Studio-only assets (audio/images permission, see `06 Audio and VFX/Audio Pipeline and Permissions.md`)
- [ ] Text through `TextService` filtering where players type text
- [ ] Paid random items show odds and respect regional policy (`09 Modern Roblox APIs.md`)
- [ ] Game icon, thumbnails, short description with the core loop

## Monetization
- Passes / developer products are created in Creator Hub; grant in `ProcessReceipt` idempotently.
- Do not sell what the tutorial needs. Sell speed, cosmetics, convenience.
- Check Roblox's current monetization policy before launch; rules change.

## Growth (organic)
- A launch code with a deadline and limited slots gives a reason to join now (`04 Data and Economy/Limited-Slot Codes.md`).
- Short vertical videos of the best 10 seconds of gameplay, link the game in the profile.
- Read the first 20 sessions of real players: where do they quit? Fix that, not the content you like.

## After launch
- Check data-store errors and remote errors daily the first week.
- Log every bug in `07 Debugging and Testing/Bug Log.md`.
- Ship small updates often; announce them in-game.
