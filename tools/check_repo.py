#!/usr/bin/env python3
"""Maintenance checks for the modello-di-gioco-4231 repository.

Run from anywhere:  python3 tools/check_repo.py
Exit code 0 = all good, 1 = something to fix. Standard library only.

1. Skill frontmatter: name equals the folder name, description present and at
   most 1024 characters, version present.
2. English skill vs Italian reading copy (docs/it/): the same files, and in
   each pair the same structure (headings per level, table rows, code blocks).
   It does not judge the translation: it catches a section, a table row or a
   file that was changed on one side only.
3. Example boards: every examples/lavagne/*.json renders with no warnings.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "modello-di-gioco-4231"
IT = ROOT / "docs" / "it"
problems = []


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^\s*([A-Za-z_-]+):\s*(.*)$", line)
        if km:
            out.setdefault(km.group(1), km.group(2).strip().strip('"'))
    return out


def structure(text):
    """Headings per level, table rows and fenced blocks, outside code fences."""
    heads, rows, fences, in_code = {}, 0, 0, False
    for line in text.splitlines():
        if line.startswith("```"):
            fences += 1
            in_code = not in_code
            continue
        if in_code:
            continue
        hm = re.match(r"^(#{1,6})\s", line)
        if hm:
            heads[len(hm.group(1))] = heads.get(len(hm.group(1)), 0) + 1
        elif line.lstrip().startswith("|"):
            rows += 1
    return {"headings": heads, "table rows": rows, "code fences": fences // 2}


def check_frontmatter():
    fm = frontmatter((SKILL / "SKILL.md").read_text(encoding="utf-8"))
    if fm.get("name") != SKILL.name:
        problems.append(f"SKILL.md: name '{fm.get('name')}' differs from folder '{SKILL.name}'")
    desc = fm.get("description", "")
    if not desc:
        problems.append("SKILL.md: description missing")
    elif len(desc) > 1024:
        problems.append(f"SKILL.md: description is {len(desc)} characters (max 1024)")
    if not fm.get("version"):
        problems.append("SKILL.md: metadata version missing")


def check_italian_copy():
    pairs = [(SKILL / "SKILL.md", IT / "SKILL.md")]
    en_refs = {p.name for p in (SKILL / "references").glob("*.md")}
    it_refs = {p.name for p in (IT / "references").glob("*.md")}
    for name in sorted(en_refs - it_refs):
        problems.append(f"docs/it/references/{name} is missing (English file exists)")
    for name in sorted(it_refs - en_refs):
        problems.append(f"docs/it/references/{name} has no English original")
    for name in sorted(en_refs & it_refs):
        pairs.append((SKILL / "references" / name, IT / "references" / name))
    for en, it in pairs:
        en_text = en.read_text(encoding="utf-8")
        it_text = it.read_text(encoding="utf-8")
        if en.name == "SKILL.md":
            en_text = re.sub(r"^---\n.*?\n---\n", "", en_text, flags=re.S)
        se, si = structure(en_text), structure(it_text)
        if en.name == "SKILL.md":
            si["code fences"] -= 1          # the Italian copy shows the frontmatter in a block
        for key in se:
            if se[key] != si[key]:
                problems.append(f"{it.relative_to(ROOT)} vs {en.relative_to(ROOT)}: "
                                f"{key} differ (EN {se[key]}, IT {si[key]})")


def check_boards():
    script = SKILL / "scripts" / "lavagna.py"
    for board in sorted((ROOT / "examples" / "lavagne").glob("*.json")):
        r = subprocess.run([sys.executable, str(script), str(board), "--check", "--strict"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            detail = (r.stderr or r.stdout).strip().replace("\n", "\n    ")
            problems.append(f"{board.relative_to(ROOT)}:\n    {detail}")


check_frontmatter()
check_italian_copy()
check_boards()
if problems:
    print("Problems found:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("All checks passed: frontmatter, Italian copy aligned, example boards clean.")
