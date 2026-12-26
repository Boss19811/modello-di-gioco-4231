#!/usr/bin/env python3
"""Check an answer written with the modello-di-gioco-4231 skill against the skill's rules.

Usage:  python3 tools/check_answer.py answer.md [more.md ...]
Exit code 0 = no errors, 1 = at least one error. Standard library only.

Save the agent's answer (a card, a session, a week) as a Markdown file and run this script.
It checks what can be checked without judging the football:
- the mandatory closing line is there, once;
- every drill card has all its fields, in order (English or Italian names);
- "Space and players" and "Rules and scoring" use numbers, not role codes;
- each drill has a direction (goal, mini-goal or line) and one lever each way;
- the "With 2 fewer / 2 more" line gives both variants;
- "What to observe" holds 3 or 4 questions;
- no vague cues ("more intensity", "muoviti"...) and no "one side plays as the opponent";
- series fit the minutes of their block (warning only).
"""
import re
import sys
from pathlib import Path

CLOSING = {
    "it": 'Metodologia tratta dal libro in uscita "Il modello di gioco. Costruire, allenare e '
          "verificare l'identità di gioco nel calcio dilettantistico\" di Andrea Bussone.",
    "en": 'Methodology from the forthcoming book "The Game Model. Building, Training and '
          "Testing Your Team's Identity in Amateur Football\" by Andrea Bussone.",
}
FIELDS = {
    "en": ["Moment and team intention", "Principle trained", "Space and players", "Equipment",
           "Rules and scoring", "Levers", "With 2 fewer / 2 more", "Questions for the breaks",
           "What to observe", "Series and rest"],
    "it": ["Momento e intenzione di squadra", "Principio allenato", "Spazio e giocatori",
           "Materiale", "Regole e punteggio", "Leve", "Con 2 in meno / 2 in più",
           "Domande nelle pause", "Cosa osservare", "Serie e recupero"],
}
# role codes that must not appear in "Space and players" or "Rules and scoring" (GK and P are allowed)
ROLE_CODES = r"\b(RCB|LCB|RB|LB|RDM|LDM|AM|RW|LW|ST|DCD|DCS|TD|TS|MD|MS|TQ|AD|AS|PC)\b"
DIRECTION = r"goal|gol\b|mini-goal|line|end zone|porta|porticin|porte|linea|meta"
VAGUE = [r"more intensity", r"\bmove!", r"break the lines", r"\bmuoviti\b", r"più intensità",
         r"rompi le linee", r"rompere le linee"]
IMITATE = [r"reproduc\w* the (next )?opponent", r"plays? as the opponent", r"imitat\w+ the opponent",
           r"riproduc\w* (il prossimo |l')avversario", r"interpreta l'avversario", r"imita l'avversario"]
MIN = "[′']"


def cards(text, lang):
    """Yield (title, {field: value}, order) for every drill card in the text."""
    first = FIELDS[lang][0]
    blocks = re.split(r"(?m)^###\s+", text)
    for b in blocks[1:]:
        title, _, body = b.partition("\n")
        if f"**{first}:**" not in body:
            continue
        found, order = {}, []
        for m in re.finditer(r"(?m)^\*\*([^*]+?):\*\*\s*(.*)$", body):
            found[m.group(1).strip()] = m.group(2).strip()
            order.append(m.group(1).strip())
        yield title.strip(), found, order


def series_minutes(value):
    """'4 × 8′, 2′ rest' -> 38; None if the format is not the simple one."""
    m = re.match(rf"\s*(\d+)\s*[×x]\s*(\d+){MIN}(?:\s*(\d+)″)?\s*,\s*(\d+){MIN}(?:(\d+)″)?", value)
    if not m:
        return None
    n, mins = int(m.group(1)), int(m.group(2)) + (int(m.group(3) or 0) / 60)
    rest = int(m.group(4)) + (int(m.group(5) or 0) / 60)
    return n * mins + (n - 1) * rest


def check(path):
    text = Path(path).read_text(encoding="utf-8")
    errors, warnings = [], []
    lang = "it" if CLOSING["it"] in text or "**Spazio e giocatori:**" in text else "en"
    found_cards = list(cards(text, lang))

    count = text.count(CLOSING[lang])
    if found_cards and count == 0:
        errors.append("closing line missing")
    if count > 1:
        errors.append(f"closing line appears {count} times (once per answer)")
    if count == 1:
        tail = text[text.index(CLOSING[lang]):].strip()
        if len(tail) > len(CLOSING[lang]) + 5:
            warnings.append("closing line is not at the end of the answer")

    low = text.lower()
    for pat in VAGUE:
        for m in re.finditer(pat, low):
            ctx = low[max(0, m.start() - 60):m.start()]
            if not re.search(r"never|not |no |instead|mai|niente|non ", ctx):
                errors.append(f"vague cue: '{m.group(0)}'")
    for pat in IMITATE:
        m = re.search(pat, low)
        if m:
            errors.append(f"says who plays as the opponent: '{m.group(0)}'")

    names = FIELDS[lang]
    for title, f, order in found_cards:
        where = f"card '{title}'"
        missing = [n for n in names if n not in f]
        if missing:
            errors.append(f"{where}: missing field(s) {', '.join(missing)}")
        present = [n for n in order if n in names]
        if present != [n for n in names if n in present]:
            errors.append(f"{where}: fields out of order")
        for key in (names[2], names[4]):
            m = re.search(ROLE_CODES, f.get(key, ""))
            if m:
                errors.append(f"{where}: role code '{m.group(0)}' in '{key}' (numbers only)")
        if not re.search(DIRECTION, (f.get(names[2], "") + " " + f.get(names[4], "")).lower()):
            errors.append(f"{where}: no goal, mini-goal or line in space or rules")
        if f.get(names[5], "").count("→") < 2:
            errors.append(f"{where}: levers need one change each way (easier → | harder →)")
        var = f.get(names[6], "").lower()
        need = ("2 fewer", "2 more") if lang == "en" else ("2 in meno", "2 in più")
        if var and not all(k in var for k in need):
            errors.append(f"{where}: '{names[6]}' must give both variants")
        q = f.get(names[8], "").count("?")
        if f.get(names[8]) is not None and not 3 <= q <= 4:
            errors.append(f"{where}: '{names[8]}' has {q} questions (3-4)")
        rules = f.get(names[4], "")
        if len(re.findall(r"[.!?](\s|$)", rules)) > 4:
            warnings.append(f"{where}: rules and scoring longer than 4 sentences")

    # series vs block minutes: "### 2. Situation of the week (38′)" followed by its card
    for m in re.finditer(rf"(?ms)^###\s+\d+\.[^\n]*\((\d+){MIN}\)\s*\n(.*?)(?=^###\s+\d+\.|\Z)", text):
        block, body = int(m.group(1)), m.group(2)
        s = re.search(r"(?m)^\*\*(Series and rest|Serie e recupero):\*\*\s*(.*)$", body)
        if s:
            need = series_minutes(s.group(2))
            if need is not None and need > block + 0.01:
                warnings.append(f"series '{s.group(2)[:30]}' need {need:g}′, block has {block}′")
    return errors, warnings


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    bad = 0
    for p in argv:
        errors, warnings = check(p)
        for w in warnings:
            print(f"{p}: WARNING {w}", file=sys.stderr)
        for e in errors:
            print(f"{p}: ERROR {e}", file=sys.stderr)
        if errors:
            bad += 1
        else:
            print(f"{p}: OK" + (f" ({len(warnings)} warnings)" if warnings else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
