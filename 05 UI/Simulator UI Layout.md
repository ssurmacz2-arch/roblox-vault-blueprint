---
title: Simulator UI Layout (throw / tycoon style)
tags: [ui, hud, mobile, layout]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Simulator UI Layout

Players of tycoons and simulators expect a familiar layout. Use it, then differentiate with palette, names and one or two mechanics.

## Layout
- **Top-left:** currency pills (icon in a circle overlapping the left edge, amount to the right).
- **Left column:** square buttons with a big icon, a label at the bottom and a keyboard hint (Shop, Index, Quests, Rebirth, Auto).
- **Right:** stat chips.
- **Bottom centre:** the main action button and power/progress bar.
- **Red dot** on a button = something to claim.

## Style
- Thick dark `UIStroke` on frames and text, bright colors with a subtle top-to-bottom gradient (gloss).
- White text with a dark outline. Corner radius 12-20 px.
- Feedback: hover 1.08x, press ~0.94x (a global handler that attaches to every button keeps this consistent).
- Icons: use custom images, not emoji or text glyphs. Emoji render in system colors and look unfinished next to custom art.

## Mobile rules
- Minimum touch target about 44x44 px (point of reference from platform guidelines; verify against Roblox's current guidance).
- Respect the safe area (notch, home bar): `ScreenGui.ScreenInsets`.
- Test at the smallest and the biggest device in the Device Simulator; check landscape.
- Anchor to edges with `AnchorPoint` + `Position` scale, not fixed pixels from the top-left.

## Scaling
- Put a `UIScale` on the root and set it from `workspace.CurrentCamera.ViewportSize`; compensate the root frame size (see `02 Luau Scripting/Luau Pitfalls.md`, "UIScale on a ScreenGui").
- Use `UIListLayout` / `UIGridLayout` plus `UIAspectRatioConstraint` instead of manual math.

## Common mistakes
- Layouts that only work in the Studio viewport size.
- Text that overflows in another language (use `TextScaled` with `UITextSizeConstraint` or leave 30% spare width).
- Every shop item is a different custom script. Build one card component and feed it data.
