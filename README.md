# Roblox Vault Blueprint

Gotowy szkielet vaulta (Obsidian + git) jako pamięć długoterminowa dla agenta AI piszącego grę na Roblox. Struktura i przykładowe notatki: zachowaj układ, podmień treść na własną grę.

## Start (3 kroki, ~5 minut)
1. Skopiuj folder do swojego projektu i otwórz go w Obsidianie (opcjonalnie) oraz w Claude Code.
2. Przeczytaj `00 Start Here.md`, potem podmień `01 Project/Game Overview.md` i `Backlog.md` na swoją grę.
3. Agent czyta `CLAUDE.md` sam: szuka w `VAULT_INDEX.md`, pisze z powrotem do vaulta po trudnym problemie.

## Co jest w środku
| Ścieżka | Po co |
|---|---|
| `CLAUDE.md` | Instrukcja dla agenta: start, praca, zapis na koniec |
| `VAULT_INDEX.md` | Jedna linia na notatkę, agent robi grep zamiast czytać wszystko |
| `00`-`08` | Notatki tematyczne: Luau, architektura, dane i ekonomia, UI, audio, debugowanie, publikacja |
| `09 Modern Roblox APIs.md` | Nowe API zamiast starych (Input Action System, Audio API, itp.) |
| `_Templates/` | Notatka, ADR, bug, spec systemu, handoff |
| `.claude/skills/` | 6 skilli: datastore, economy, secure-remotes, debugging, performance-audit, vault-research |
| `tools/make_index.py` | Przebudowa `VAULT_INDEX.md`: `python tools/make_index.py` |

## Zasady
- Każda notatka ma `evidence:` (roblox-docs / measured / rule-of-thumb / unverified). Nie traktuj `unverified` jak faktu.
- Zero sekretów w vaultcie.
- Notatki krótkie, jedna myśl, przykład zamiast teorii.

## Licencje
MIT (`LICENSE`). Skille z cudzych repo: `THIRD_PARTY.md`, `LICENSE-mvvthw.txt`, `LICENSE-Goldenyan0.txt`.
