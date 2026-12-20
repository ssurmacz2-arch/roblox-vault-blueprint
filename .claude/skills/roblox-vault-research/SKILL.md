---
name: roblox-vault-research
description: Consult this Roblox game-development vault automatically, without being asked, whenever you work on anything Roblox (Luau scripts, Studio, remotes, DataStores, UI, audio, VFX, monetization, performance, debugging, shipping). Before writing, reviewing or debugging Roblox code or answering a Roblox question, grep the vault index for the APIs and topics involved and apply what the matching notes say. Also use when the user says "check the vault" or "look it up in my notes".
---
<!-- Adapted from https://github.com/Goldenyan0/roblox-claude-skills (MIT, (c) 2026 Goldenyan0): same research method, rewritten for this smaller vault layout. -->
# Roblox Vault Research

The vault is a folder of Markdown notes about making Roblox games. Every note carries an `evidence:` label in its front matter. Your job: find the right notes fast, answer from them, and say exactly where the answer came from.

## Evidence labels (highest to lowest trust)

1. `roblox-docs`: copied from official docs. Still check the date: platform facts go stale.
2. `measured`: observed in a real game of ours. True for that game; may not generalise.
3. `rule-of-thumb`: advice, not a fact. Say so when you pass it on.
4. `unverified`: never upgrade to fact. Repeat it as unverified.

## Procedure

1. **Skim the index.** Grep `VAULT_INDEX.md` for the API names, services and topic words in the task (`ProcessReceipt`, `UpdateAsync`, `RemoteEvent`, `ScreenGui`, `Sound`). Each line is `path | tags | first sentence`. Open the two or three best matches.
2. **Fall back to the map.** If nothing matches, read `00 Start Here.md` and pick the section folder.
3. **Search content.** API names are better search terms than prose. Front matter has `tags: [...]`; common tags: `luau`, `networking`, `datastore`, `economy`, `ui`, `audio`, `debugging`, `shipping`.
4. **Read headings first, then the section that answers.** Notes end with "Common mistakes" and a checklist: fastest way to get the rules. Follow `[[links]]` only if the first note is not enough.
5. **Check `Open Questions.md`** before giving a number or platform rule. If the topic is listed, tell the user it is disputed and give both sides.
6. **Check `09 Modern Roblox APIs.md`** before suggesting a system (input, audio, character movement, server authority). Prefer the modern API it lists over the old one you remember.
7. **Use `Glossary.md`** for unclear terms instead of inventing definitions.
8. **Answer, then cite.** Plain words, concrete numbers from the notes, then the list of notes used. Adapt the note's code instead of writing from memory.

## Hard rules

- Never present your own memory as what the vault says. If the vault does not cover it, say "the vault does not cover this" and label what you add as general knowledge.
- Never invent API members, limits, prices or policies. If neither the vault nor the official docs confirm it, say it is unverified.
- Research is read-only. Add or edit notes only when the user asks, or at the end of a task when you learned something worth keeping: then use the templates in `_Templates/` and add the note to `VAULT_INDEX.md`.
- Quote at most a few lines; summarise the rest.

## Report format

End every research answer with:

```
Notes used:
- <vault path 1>
- <vault path 2>
Open questions touched: <none, or the topic and both claims>
Labels: <which facts were roblox-docs / measured / rule-of-thumb / unverified>
```

## Checks before finishing

- [ ] Started from the index, `00 Start Here.md` or a section folder.
- [ ] Every number in the answer appears in a note you read, with its label.
- [ ] `Open Questions.md` checked for the topic.
- [ ] Time-sensitive facts flagged with the note's date.
- [ ] Notes used are listed by path.
