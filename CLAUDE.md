# CLAUDE.md - Roblox game-dev vault

This folder is the long-term memory for one Roblox game project. Read it before you write code.

## Start of every task
1. `grep -i "<topic or API name>" VAULT_INDEX.md`, then read the 2-3 matching notes. The skill `roblox-vault-research` does this; use it for any Roblox work.
2. Read `01 Project/Game Overview.md` and `01 Project/Backlog.md` if you do not know the game yet.
3. Check `Open Questions.md` and `07 Debugging and Testing/Bug Log.md` for the area you will touch.
4. Before choosing an API for audio, input, movement, animation or paid random items, read `09 Modern Roblox APIs.md`.

## While working
- The server decides; the client asks (see `03 Architecture and Networking/Server Authority and Remotes.md`).
- Tuning numbers go in one `Config` module, not scattered.
- Verify by running the game, not only by reading code.
- Label claims with their evidence: `roblox-docs`, `measured`, `rule-of-thumb`, `unverified`. Never present `unverified` as fact.

## End of every task (write back)
- Solved a hard problem -> add an entry to `07 Debugging and Testing/Bug Log.md` (symptom, cause, fix, dead ends).
- Made a design decision -> new ADR from `_Templates/ADR.md` in `01 Project/Decisions/`.
- Learned a reusable rule -> add it to the matching note, or create one from `_Templates/Note.md`.
- Not sure about a fact -> add a line to `Open Questions.md`.
- Add new notes to `VAULT_INDEX.md` (one line: path | tags | first sentence).

## Skills in `.claude/skills/`
| Skill | Use for |
|---|---|
| `roblox-vault-research` | Look things up in this vault first |
| `roblox-datastore` | Player data saving with session locking |
| `roblox-economy` | Currencies, prices, progression design |
| `roblox-secure-remotes` | Reviewing / writing RemoteEvents safely |
| `roblox-debugging` | Systematic debugging, breakpoints |
| `roblox-performance-audit` | Frame spikes, memory, MicroProfiler |

## Rules
- No secrets (API keys, cookies, tokens) in this vault, ever.
- Ask before anything irreversible or external: publishing, deleting data, spending Robux, sending messages.
- Keep notes short. One idea per note. Examples over theory.
