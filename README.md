# Roblox Vault Blueprint

A ready-made vault skeleton (Obsidian + git) that works as long-term memory for an AI agent building a Roblox game. The notes are examples: keep the structure, replace the content with your own game.

## Start (3 steps, ~5 minutes)
1. Click **Use this template** on GitHub, clone your copy, and open the folder in Claude Code (and in Obsidian, optionally).
2. Read `00 Start Here.md`, then replace `01 Project/Game Overview.md` and `Backlog.md` with your own game.
3. The agent reads `CLAUDE.md` by itself: it searches `VAULT_INDEX.md` first, and writes back to the vault after solving a hard problem.

## What is inside
| Path | Purpose |
|---|---|
| `CLAUDE.md` | Agent instructions: how to start, work, and write back at the end |
| `VAULT_INDEX.md` | One line per note, so the agent greps instead of reading everything |
| `00`-`08` | Topic notes: Luau, architecture, data and economy, UI, audio, debugging, shipping |
| `09 Modern Roblox APIs.md` | New APIs to use instead of the old ones (Input Action System, Audio API, etc.) |
| `_Templates/` | Note, ADR, bug entry, system spec, session handoff |
| `.claude/skills/` | 6 skills: datastore, economy, secure-remotes, debugging, performance-audit, vault-research |
| `tools/make_index.py` | Rebuilds `VAULT_INDEX.md`: `python tools/make_index.py` |

## Rules
- Every note has an `evidence:` field (roblox-docs / measured / rule-of-thumb / unverified). Never treat `unverified` as fact.
- No secrets in the vault, ever.
- Keep notes short: one idea per note, examples over theory.

## Licenses
MIT (`LICENSE`). Skills adapted from other repos: see `THIRD_PARTY.md`, `LICENSE-mvvthw.txt`, `LICENSE-Goldenyan0.txt`.
