#!/usr/bin/env python3
"""Build docs/guides/modello-4231-gemini.zip, the version of the skill to upload to Gemini.

Run from anywhere after changing the skill:  python3 tools/build_gemini_pack.py
Standard library only. See docs/guides/gemini.md for how coaches use the file.

Gemini (tested on a free account, December 2026) refuses to use a skill that contains a
script. This version leaves out the tactical boards: scripts/lavagna.py, its reference and the
instructions that need them. SKILL.md is in the main folder of the zip, as Gemini asks.
Every edit must match exactly once: if SKILL.md changes, this script stops and says where.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "modello-di-gioco-4231"
PACK = ROOT / "docs" / "guides" / "modello-4231-gemini.zip"

EDITS = [
    (r", turns a few post-match facts and the next opponent into a corrective week and "
     r"counter-moves, and draws each drill on a tactical board \(static SVG.*?the runs\)\.",
     ", and turns a few post-match facts and the next opponent into a corrective week and "
     "counter-moves."),
    (r" a tactical board or diagram,", ""),
    (r" lavagna tattica,", ""),
    (r"compatibility: [^\n]*\n", ""),
    (r"\| Drawing a drill or a principle on the tactical board \|[^\n]*\n", ""),
    (r"When you can write files in the user's workspace, every drill.*?asks for no boards\.\n", ""),
    (r"   If the user asked for a shape or principle board.*?before the blocks\.\n", ""),
    (r"   A principle board, if any, comes right after[^\n]*\n", ""),
    (r"### Tactical board\n.*?(?=\n## 8\.)",
     "### Tactical boards\n\nThis version has no tactical boards. Mention them only if the user asks "
     "for one: say in\none line that they are in the full skill at "
     "https://github.com/Boss19811/modello-di-gioco-4231,\nand describe the set-up in words.\n"),
    (r" Every board also carries it, in the `credit` field\.", ""),
    (r"; each\nboard has as many dots.*?no warnings`\.", "."),
]

text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
version = re.search(r'version: "(.*?)"', text).group(1)
for pattern, new in EDITS:
    text, n = re.subn(pattern, lambda _: new, text, flags=re.S)
    if n != 1:
        sys.exit(f"SKILL.md: expected one match, found {n}: {pattern}")
if re.search(r"lavagna|scripts/|\.svg", text):
    sys.exit("SKILL.md: a mention of the board script is left")

files = {"SKILL.md": text}
for p in sorted((SKILL / "references").glob("*.md")) + [SKILL / "assets" / "squadra.md"]:
    if p.name != "lavagna-tattica.md":
        files[p.relative_to(SKILL).as_posix()] = p.read_text(encoding="utf-8")

with zipfile.ZipFile(PACK, "w", zipfile.ZIP_DEFLATED) as z:
    for name, content in files.items():
        # fixed date: the zip changes only when the content does
        info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, content.encode("utf-8"))
print(f"{PACK.relative_to(ROOT)}: version {version}, {len(files)} files")
