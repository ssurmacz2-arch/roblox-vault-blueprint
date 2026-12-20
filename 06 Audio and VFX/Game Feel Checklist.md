---
title: Game Feel Checklist ("juice")
tags: [vfx, feedback, ui, polish]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Game Feel Checklist

Principle: **every player action gets visual + audio feedback.** A click with no response feels broken, even if it works.

## Per action
| Action | Visual | Audio |
|---|---|---|
| Any button press | scale to ~0.92 and back (one global handler) | soft click |
| Click anywhere | small expanding ring at the cursor, fades in 0.3 s | none or very quiet |
| Blocked / error | button wobble (small rotation back and forth) + toast | low "nope" |
| Gain currency | number pops, flies to the counter | coin tick |
| Purchase | card flash, then equip animation | buy sound |
| Level up / unlock | screen-wide effect, banner | fanfare |
| Hit / impact | particles + camera shake proportional to force | impact |

## Camera shake that is visible
- `Humanoid.CameraOffset` is simple and works with the default camera; keep amplitude small (≈0.2-0.6 studs) and decay fast. If it is "barely visible", it is too small, not broken.
- For heavy moments add an effect that is not the camera: particles, a flash `Frame`, a shockwave ring on the ground.
- Always reset the offset to `Vector3.zero` when done (test: shake, then check the value).

## Big-moment purchases
A rare/expensive item should be an event, not a toast: close the shop, drop a crate from the sky, impact sound + particles, open it, reveal the item with a flash. Reuse it for every rare unlock so the effort pays off often.

## Global handlers beat per-button code
One script scans `PlayerGui` descendants (`DescendantAdded` too) and attaches press scale via a `UIScale` named `PressScale`. New buttons get feedback for free.

## Rules
- Keep effects short (under 1 s) and skippable.
- Do not stack three screen shakes: take the max, not the sum.
- Respect a "reduce motion" setting if you add one.
- Test on mobile: effects that run at 60 fps on desktop can drop frames on low-end phones.
