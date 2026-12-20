---
title: Debugging Method
tags: [debugging, process]
evidence: rule-of-thumb
updated: 2026-12-21
---
# Debugging Method

The loop that saves hours: **reproduce -> narrow -> find the cause -> fix the cause -> verify -> write it down.**

1. **Reproduce.** If you cannot trigger it on purpose, you cannot know you fixed it. Write the exact steps.
2. **Read the actual error** (Output, `get_console_output` in the MCP). The first red line is usually the real one; later ones follow from it.
3. **Narrow.** Is it client or server? Which script? Bisect: disable half, see if it persists.
4. **Find the cause, not the symptom.** Ask "why" until you reach something you can change. Tutorial step skipped? Not "add a delay", but "what credited the step: any Scriptable camera did".
5. **Fix once, in shared code**, then grep for other callers of the same function.
6. **Verify the way a player would:** run the game, perform the action. A passing script test is not enough for UI.
7. **Log it** in `07 Debugging and Testing/Bug Log.md` (symptom, cause, fix, dead ends).

## Tools
- Output window / `print` with a prefix (`[Shop]`), removed afterwards.
- Breakpoints for flow problems (see skill `roblox-debugging`).
- `warn` for expected-but-bad situations, `error` for bugs.
- MicroProfiler for frame spikes (skill `roblox-performance-audit`).
- Linter: catches shadowed variables and unused locals before runtime.

## Habits
- Change one thing at a time.
- If three attempts fail, stop and question the assumption you keep making.
- Do not "fix" by wrapping in `pcall` unless failure is expected and handled.
