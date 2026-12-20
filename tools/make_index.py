"""Regenerate VAULT_INDEX.md: path | tags | first sentence. Run from the vault root: python tools/make_index.py"""
import os
import re

SKIP = {"VAULT_INDEX.md", "README.md", "CLAUDE.md", "THIRD_PARTY.md"}
rows = []
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("_Templates", "tools")]
    for f in files:
        if not f.endswith(".md") or f in SKIP:
            continue
        p = os.path.join(root, f)[2:].replace(os.sep, "/")
        t = open(p, encoding="utf-8").read()
        m = re.search(r"tags:\s*\[(.*?)\]", t)
        body = re.sub(r"^---.*?---\s*", "", t, flags=re.S)
        body = re.sub(r"^#.*\n", "", body, count=1).strip()
        first = next((l.strip() for l in body.splitlines() if l.strip() and not l.startswith("#")), "")
        rows.append((p, m.group(1) if m else "", first))
rows.sort()
out = "# Vault Index\n\nOne line per note: `path | tags | first sentence`. Grep this first. Regenerate with `python tools/make_index.py`.\n\n"
out += "".join(f"{p} | {t} | {s}\n" for p, t, s in rows)
open("VAULT_INDEX.md", "w", encoding="utf-8").write(out)
print(len(rows), "notes indexed")
