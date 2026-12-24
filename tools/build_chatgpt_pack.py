#!/usr/bin/env python3
"""Build docs/guides/modello-4231-chatgpt.zip, the three files for a ChatGPT project.

Run from anywhere after changing the skill:  python3 tools/build_chatgpt_pack.py
Standard library only. See docs/guides/chatgpt.md for how coaches use the files.

1-rules.md    SKILL.md without the frontmatter
2-method.md   every reference, plus the team file template without its example values, in one file
lavagna.py    the tactical board script, unchanged
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "modello-di-gioco-4231"
PACK = ROOT / "docs" / "guides" / "modello-4231-chatgpt.zip"

skill_md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
version = re.search(r'version: "(.*?)"', skill_md).group(1)
note = (f"<!-- Andrea Bussone, CC BY-NC-ND 4.0. Built from the skill modello-di-gioco-4231, "
        f"version {version}: https://github.com/Boss19811/modello-di-gioco-4231 -->\n")

rules = note + """\
> **How the files fit together.** These are the rules to follow. Where they name a file such as
> `references/principi.md` (or just `principi.md`), read the part with that name in `2-method.md`.
> `assets/squadra.md` is the last part of `2-method.md`: an empty template, not the user's team.
> `scripts/lavagna.py` is the file `lavagna.py`.

""" + re.sub(r"^---\n.*?\n---\n", "", skill_md, count=1, flags=re.S).lstrip()

# In a project every file is read as the user's own, so ChatGPT took the example values of the
# template for the real team: keep the field names and leave the values out.
FIELD = re.compile(r"^(- \*\*.+?:\*\*) .+$", re.M)
team = (SKILL / "assets" / "squadra.md").read_text(encoding="utf-8")
team, blanked = FIELD.subn(r"\1", team)
if not blanked or blanked != team.count("\n- **"):
    raise SystemExit("assets/squadra.md: some fields still have example values")

parts = [(p.name, p.read_text(encoding="utf-8")) for p in sorted((SKILL / "references").glob("*.md"))]
parts.append(("squadra.md", team))
method = note + "# Method: the references of the skill in one file\n\nParts, in order:\n\n"
method += "".join(f"- PART {name}\n" for name, _ in parts)
for name, text in parts:
    method += f"\n---\n\n# PART {name}\n\n{text.strip()}\n"

files = {
    "1-rules.md": rules,
    "2-method.md": method,
    "lavagna.py": (SKILL / "scripts" / "lavagna.py").read_text(encoding="utf-8"),
}
with zipfile.ZipFile(PACK, "w", zipfile.ZIP_DEFLATED) as z:
    for name, text in files.items():
        # fixed date: the zip changes only when the content does
        info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, text.encode("utf-8"))
print(f"{PACK.relative_to(ROOT)}: version {version}, {len(files)} files")
