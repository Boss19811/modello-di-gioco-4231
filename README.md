[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC_BY--NC--ND_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)

# Modello di gioco 1-4-2-3-1 – Agent Skill for football coaches

> **It is not an app: it is a free method you add to ChatGPT, Claude or Gemini.**
> Step-by-step guides: [ChatGPT](docs/guides/chatgpt.md#english) · [Claude](#install-claude-ai) · [Gemini](docs/guides/gemini.md#english)
>
> 🇮🇹 **Non è un'app: è un metodo gratuito da aggiungere a ChatGPT, Claude o Gemini.**
> Guide passo passo: [ChatGPT](docs/guides/chatgpt.md#italiano) · [Claude](#installa-claude-ai) · [Gemini](docs/guides/gemini.md#italiano)

> **Free version.** The book, with the full method and its own drills, is coming in 2027.
> [Subscribe on Substack](https://substack.com/@boss1981) to be notified.

![A tactical board drawn by the skill: one example of how the drill develops, with the ball moving along the numbered passes and the players making their runs](docs/media/lavagna-animata-en.gif)

*Ask your AI agent for a session: it writes the drill cards and draws each one on an
animated tactical board.*

**Install** · claude.ai: download
[`modello-di-gioco-4231-skill.zip`](https://github.com/Boss19811/modello-di-gioco-4231/releases/latest/download/modello-di-gioco-4231-skill.zip)
and upload it ([how](#install-claude-ai)) · [Gemini](docs/guides/gemini.md) ·
[ChatGPT](docs/guides/chatgpt.md) · Claude Code, Copilot, Cursor, Codex, Gemini CLI and more:
`npx skills add Boss19811/modello-di-gioco-4231` · [70-second demo video](docs/media/demo.mp4)

https://github.com/user-attachments/assets/07122b27-a6e0-4b4c-8792-2995108bcfd3

**[English](#english) · [Italiano](#italiano)**

---

<a id="english"></a>

## English

A free **Agent Skill** that turns your AI assistant (claude.ai, Claude Code, GitHub Copilot,
Cursor and other agents) into a training assistant built around a **positional 1-4-2-3-1
game model**.

It is made for coaches of amateur first teams, from the lowest regional divisions
(Italian Terza Categoria) up to Serie D, and for youth coaches: people who usually have
**two or three sessions a week**, little time and real players with jobs. It also serves
**professional teams** (Serie C, B, A) that train **five times a week with a double session**.

The methodology comes from the forthcoming book by UEFA A coach Andrea Bussone,
*The Game Model. Building, Training and Testing Your Team's Identity in Amateur Football*.

### What the skill does

- **Designs situational drills**: "situation first, then questions", with the six levers
  (space, number of players, goals and mini-goals, scoring rules, time, restart of play).
  Every card lists the **equipment** to set up and a variant for **2 players fewer or 2 more**.
- **Builds single sessions and weekly microcycles** with 2 or 3 sessions (amateurs) or
  5 sessions with the Wednesday double session (professionals), plus the Monday-on-the-pitch
  variant and the week with a midweek match, organised by dominant: tension, duration, speed.
- **Explains the model**: 2+4 / 3+2 build-up, 2-3-5 / 2-2-6 attack, 4-4-2 / 4-5-1 defence,
  the 1-3-5-2 alternative, the 10 key principles, complementary pairs, pressing triggers and
  how to count the rest defence.
- **Speaks a precise coaching language**: no "move!" or "more intensity", but which space,
  who and when.
- **Asks at most 4 questions** before planning (category, sessions per week, moment of the
  game, opponent or pressure). Say "proceed" and it uses sensible defaults and states them.
- **Remembers your team** if you keep an optional `squadra.md` file (category, training
  days, pitch, equipment, usual numbers): fewer questions every time. Template in
  [`assets/squadra.md`](skills/modello-di-gioco-4231/assets/squadra.md).
- **Maps the season**: what to teach when, moving to the next layer of the model only when
  the previous one holds.
- **Turns your last match into next week's plan**: paste a few facts in two short lines (where
  you lost the ball, how you conceded, where the build-up got stuck, fitness and absences, the
  next opponent's system and press) and it picks the problem of the week, the 1-4-2-3-1 answer
  (2+4 or 3+2 build-up, pressing triggers, rest-defence count, line-up by available players)
  and the days to train it. It works from what you write: it does not watch video.
- **Replies in your language** (English or Italian) and ends every card with a reference to
  the book.
- **Draws every drill on a tactical board**: a static SVG and an interactive HTML board for
  the tablet or the dressing-room screen: drag the players, press play to watch one example of
  how the drill develops (the ball moves along the numbered passes and the players make their
  runs) or go one step at a time while you explain it, print it or save it as PNG. It works
  with a finger on tablets and phones, undoes the last move, and lets you pick each team's bib
  colour (red, blue, fluo yellow, green, white, orange, black). For a
  session or a week you also get one printable page with all the boards. Players are
  unlabelled dots: the board shows what can happen, never who is who. Role codes appear only
  on the boards that explain a shape or a principle.

| | |
|---|---|
| ![Drill board](examples/lavagne/01-fuori-dalla-pressione-a-due.svg) | ![Principle board](examples/lavagne/03-costruzione-2-4-contro-due-punte.svg) |

### Repository structure

```
modello-di-gioco-4231/
├─ README.md
├─ LICENSE                         CC BY-NC-ND 4.0, official legal code
├─ CHANGELOG.md · CONTRIBUTING.md
├─ .claude-plugin/                 Claude Code plugin and marketplace manifests
├─ skills/modello-di-gioco-4231/   ← the skill to install
│  ├─ SKILL.md
│  ├─ scripts/lavagna.py           tactical board generator (Python 3, no extra packages)
│  ├─ assets/squadra.md            optional team file template
│  └─ references/
│     ├─ sistema-4231.md
│     ├─ linguaggio-comune.md
│     ├─ principi.md
│     ├─ progettazione-esercitazioni.md
│     ├─ settimana-dilettanti.md
│     ├─ settimana-professionisti.md
│     ├─ codici-ruolo.md
│     ├─ analisi-partita-e-avversario.md
│     ├─ mappa-stagione.md
│     └─ lavagna-tattica.md
├─ docs/it/                        Italian version of SKILL.md and references (reading only)
├─ docs/guides/                    Guides for Gemini and ChatGPT, with the files to upload
├─ docs/media/                     Animated boards, demo video, social preview
├─ index.html · site/ · sitemap.xml  Web page (GitHub Pages); google*.html proves site ownership
├─ examples/                       Outputs generated with the skill
│  └─ lavagne/                     Boards of example 4 (.json, .svg, .html, index.html)
├─ evals/                          Behaviour tests for `claude plugin eval`
├─ tools/check_repo.py             Maintenance checks (see below)
├─ tools/check_answer.py           Checks a saved answer against the skill's rules
├─ tools/build_chatgpt_pack.py     Rebuilds the files for ChatGPT after a change to the skill
├─ tools/build_gemini_pack.py      Rebuilds the file for Gemini (the skill without the boards)
└─ .github/                        Checks at every push, release on every tag, issue templates
```

### Installation

<a id="install-claude-ai"></a>

#### claude.ai (web and desktop app): no programming needed

1. Download [**`modello-di-gioco-4231-skill.zip`**](https://github.com/Boss19811/modello-di-gioco-4231/releases/latest/download/modello-di-gioco-4231-skill.zip)
   (direct link to the latest version). Do not unzip it. From the
   [releases page](https://github.com/Boss19811/modello-di-gioco-4231/releases), the file is at
   the bottom, under **Assets**: do not take the two "Source code" files.
2. In claude.ai, turn on code execution: **Settings → Capabilities → "Code execution and file
   creation"** (in the newer layout: "Create and edit files"). On Team and Enterprise plans an
   owner enables skills in **Organization settings → Plugins & skills**.
3. Click **Plugins** in the sidebar (or go to claude.ai/plugins) → **Add** → **Upload plugin**
   and choose the zip. If your sidebar still shows **Customize**: Customize → Skills → **+** →
   Create skill → Upload a skill. When it is done, the page of the plugin opens, marked as added,
   with the skill listed inside.
4. Use the button on that page to try it in a chat, or open a new chat, and ask for a session. With code execution on, Claude can run the board
   script itself and give you the `.svg` and `.html` files to download.

Available on Free, Pro, Max, Team and Enterprise plans
([Anthropic help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).

#### Gemini and ChatGPT: no programming needed

- [**Guide for Gemini**](docs/guides/gemini.md): upload its own zip from the Gemini website
  (sessions, drills and weeks, without the tactical boards).
- [**Guide for ChatGPT**](docs/guides/chatgpt.md): upload the skill, or create a project with
  three files if your account has no skill upload.

#### One line with npx (Claude Code, Copilot, Cursor, Codex, Gemini CLI, OpenCode and more)

With [Node.js](https://nodejs.org) installed, run in your project folder:

```bash
npx skills add Boss19811/modello-di-gioco-4231
```

It asks which tools you use and copies the skill to the right folder. Add `-g` to install it
for all your projects.

#### Claude Code plugin

```text
/plugin install modello-di-gioco-4231 --marketplace Boss19811/modello-di-gioco-4231
```

(On Claude Code versions before 2.1.275: `/plugin marketplace add Boss19811/modello-di-gioco-4231`,
then `/plugin install modello-di-gioco-4231@modello-di-gioco`.)

#### Copy the folder by hand

Download the repository from [github.com/Boss19811/modello-di-gioco-4231](https://github.com/Boss19811/modello-di-gioco-4231) (green **Code** button → *Download ZIP*, or `git clone`), then copy
the folder **`skills/modello-di-gioco-4231/`** (the whole folder, not only `SKILL.md`) into
the skills folder of your tool. The folder name must stay `modello-di-gioco-4231`.

| Tool | Project (only this project) | Personal (all your projects) |
|---|---|---|
| **Claude Code** | `.claude/skills/modello-di-gioco-4231/` | `~/.claude/skills/modello-di-gioco-4231/` |
| **GitHub Copilot** (VS Code, CLI, cloud agent) | `.github/skills/modello-di-gioco-4231/` | `~/.copilot/skills/modello-di-gioco-4231/` |
| **Cursor** | `.cursor/skills/modello-di-gioco-4231/` | `~/.cursor/skills/modello-di-gioco-4231/` |
| **Codex** | `.agents/skills/modello-di-gioco-4231/` | `~/.agents/skills/modello-di-gioco-4231/` |
| **Gemini CLI** | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` |
| **OpenCode** | `.opencode/skills/`, `.claude/skills/` or `.agents/skills/` | `~/.config/opencode/skills/` or `~/.agents/skills/` |
| **Amp** | `.agents/skills/` or `.claude/skills/` | `~/.config/agents/skills/` or `~/.agents/skills/` |

Example (macOS / Linux, personal install for Claude Code):

```bash
git clone https://github.com/Boss19811/modello-di-gioco-4231.git modello-di-gioco-4231
mkdir -p ~/.claude/skills
cp -r modello-di-gioco-4231/skills/modello-di-gioco-4231 ~/.claude/skills/
```

Notes:
- **One folder for several tools**: Copilot, Cursor, OpenCode and Amp also read
  `.claude/skills/`, and almost every tool reads `.agents/skills/`. If you use more than one
  tool in the same project, a single copy in `.agents/skills/` (or `.claude/skills/` without
  Codex and Gemini CLI) is enough.
- Restart the agent (or open a new chat) after copying. In Claude Code you can also call the
  skill directly with `/modello-di-gioco-4231`.
- **Tactical boards need Python 3** (already on macOS and most Linux systems; on Windows,
  install it from python.org) and an agent that can write files in your project. Boards are
  saved in a `lavagne/` folder. Without Python, the skill still writes the cards and saves the
  board descriptions, with the command to draw them later.
- Paths checked on the official documentation in December 2026:
  [Claude Code](https://code.claude.com/docs/en/skills),
  [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills),
  Cursor (cursor.com/docs/skills, which currently redirects to a new documentation domain),
  [Codex](https://learn.chatgpt.com/docs/build-skills),
  [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/),
  [OpenCode](https://opencode.ai/docs/skills/), [Amp](https://ampcode.com/manual/agent-skills).
  Tools change quickly: if a path does not work, check your tool's current docs.
- **Tested with** Claude models (Claude Code and the behaviour tests in `evals/`). The other
  tools read the same open Agent Skills format but have not been run through the tests yet:
  feedback is welcome.

### Ready-made prompts

**1. A situational session**

```text
I coach a Promozione team (regional amateur level) and we play a 1-4-2-3-1. Against teams
that defend in a 4-4-2 mid block our attacking midfielder never receives facing forward
between the lines, and we end up crossing from deep. Create a situational training session
for Thursday. We train three times a week (Tuesday, Thursday, Friday) and play on Sunday.
```

Result: [`examples/01-situational-session-en.md`](examples/01-situational-session-en.md)

**2. A typical week with 3 sessions**

```text
I coach an Eccellenza team with a 1-4-2-3-1. We train on Tuesday, Thursday and Friday and
play on Sunday. Last Sunday we conceded two counter-attack goals after losing the ball in
their half. Our next opponent plays with two strikers and a very fast winger who stays high.
Plan my typical week with 3 training sessions.
```

The Italian version of this prompt was used for
[`examples/02-settimana-3-sedute-it.md`](examples/02-settimana-3-sedute-it.md): the skill
answers in the language of the prompt.

**3. A professional week: 5 sessions with the Wednesday double**

```text
I coach a Serie C team with a 1-4-2-3-1. We train five times a week, with a double session
on Wednesday, and play on Sunday. Last Sunday we pressed almost always without waiting for
the trigger and they beat our first line of pressure many times. Our next opponent builds
up with three centre-backs and two holding midfielders. Plan my week.
```

The Italian version of this prompt was used for
[`examples/03-settimana-professionisti-it.md`](examples/03-settimana-professionisti-it.md).

**4. A session with tactical boards**

```text
I coach an Eccellenza team with a 1-4-2-3-1. We train on Tuesday, Thursday and Friday and
play on Sunday. Against teams that press high with two strikers we struggle to build out from
the back. Prepare my Thursday session with the tactical boards of the drills, and a board
that shows how we set up in the build-up.
```

The Italian version of this prompt was used for
[`examples/04-seduta-con-lavagne-it.md`](examples/04-seduta-con-lavagne-it.md); its boards are in
[`examples/lavagne/`](examples/lavagne/).

**5. The week after a match, from a few facts**

```text
I coach a Promozione team with a 1-4-2-3-1. We train on Tuesday, Thursday and Friday and play
on Sunday. Plan the corrective week from last Sunday's match:
MATCH: L 1-2 away | LOST: left wing, our third, ~8 | CONCEDED: 1) counter after our corner 2) cross from our right | BUILD-UP: their 2 strikers on CBs and GK, we went long | FITNESS: faded after 60′; RB injured
OPP: 4-4-2 | PRESS: high, 2 strikers, on back passes | THEY BUILD: long to a tall striker | THREATS: fast left winger stays high
```

Every field is optional and Italian keys work too. The format is explained in
[`references/analisi-partita-e-avversario.md`](skills/modello-di-gioco-4231/references/analisi-partita-e-avversario.md).

**6. A season map**

```text
Map my season: Prima Categoria (regional amateur), three sessions a week, league from
September to May with a Christmas break. We start from zero with the 1-4-2-3-1.
```

### Maintenance checks

`python3 tools/check_repo.py` checks: the skill's frontmatter; that the Italian copy in
`docs/it/` has the same files and the same structure (headings, table rows, code blocks) as the
English skill, so a change made on one side only is caught; that every example board renders
with no warnings; that every example answer follows the skill's rules; that the plugin files
and the changelog match the skill's version. GitHub runs it at every push (the *Actions* tab),
and pushing a tag such as `v1.6.0` publishes a release with the claude.ai zip.

`python3 tools/check_answer.py answer.md` checks any answer you saved: closing line, card
fields, numbers instead of role codes, a goal or line in every drill, levers, the 2 fewer /
2 more line, 3-4 observation questions, no vague cues.

**Behaviour tests**: `evals/` holds 14 test requests in English and Italian for
[`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) (they use your Claude
plan). Run `claude plugin eval . --ablation none --runs 1` from the repository folder; the
board test also needs `--allow-tools Write "Bash(python3 *)"`.
The board script also checks each board by itself and prints a warning when dots overlap,
cover a number or a label, or do not match the card.

### Privacy, minors and health

- Refer to players by role, number, first name or initials. Do not paste health data, dates
  of birth or contacts, above all of minors, and do not put them in `squadra.md`.
- The skill gives no medical advice: for pain, injuries or return to play it refers to the
  medical staff, and plans the session for the other players.
- The skill does not watch matches or video: match analysis works only from what you write.
- Everything stays in your AI tool: the skill sends nothing anywhere.

### Where the method comes from

- **From the book** (summarised in new words): the 1-4-2-3-1 model and its shapes, the
  principles of the four moments, the shared coaching language, how a situational drill is
  designed, the 3-session and 5-session weeks.
- **Whose ideas the book builds on**: the four phases of the action, the team and individual
  intentions and the four criteria come from R. Verheijen and R. Marić, *Analysing Football*
  (Football Coach Evolution, 2024), which builds on J. Tamboer's *Football Theory*, and from
  R. Verheijen and M. Lucassen, *Designing Training Situations* (Football Coach Evolution, 2025).
  The four advantages are the superiorities described by F. Seirul·lo. The week follows tactical
  periodisation, as in J. Couto Reis, *La sustentabilidad del Morfociclo Patrón* (MC Sports, 2018).
  The book lists its sources chapter by chapter. Wording, examples and boards are the author's;
  none of these authors has reviewed or endorsed the skill.
- **Adaptations by the skill** (always declared in its answers): the 2-session week, the
  details of the Wednesday double session, the compact match input and the absence cases, the
  season map, the youth adaptations, the equipment line and the 2 fewer / 2 more variant, the
  tactical board.
- **Exclusive to the book**: see below.

### What is not in the skill

The skill summarises the method in new words. The book's field stories, case studies,
complete indicator tables, its two-session week, its eight-week starting guide and its
catalogue of drills stay **exclusive to the book**. The drills the skill writes are original,
built with the book's method.

### License

© 2026 Andrea Bussone. Released under
[Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International](https://creativecommons.org/licenses/by-nc-nd/4.0/)
(see [`LICENSE`](LICENSE)). You may use the skill and share it unchanged, for non-commercial
purposes, with credit to the author. Modified versions may not be distributed. The sessions
and drills the skill generates for your team are yours to use in training.

---

<a id="italiano"></a>

## Italiano

> **Non è un'app: è un metodo gratuito da aggiungere a ChatGPT, Claude o Gemini.**
> Guide passo passo: [ChatGPT](docs/guides/chatgpt.md#italiano) · [Claude](#installa-claude-ai) · [Gemini](docs/guides/gemini.md#italiano)

> **Versione gratuita.** Il libro, con il metodo completo e le sue esercitazioni, esce nel 2027.
> [Iscriviti su Substack](https://substack.com/@boss1981) per essere avvisato.

![Una lavagna tattica disegnata dalla skill: un esempio di sviluppo dell'esercitazione, con la palla che segue i passaggi numerati e i giocatori che fanno i loro movimenti](docs/media/lavagna-animata-it.gif)

*Chiedi una seduta al tuo agente di intelligenza artificiale: scrive le schede delle
esercitazioni e disegna ciascuna su una lavagna tattica animata.*

Una **Agent Skill** gratuita che trasforma il tuo assistente di intelligenza artificiale
(claude.ai, Claude Code, GitHub Copilot, Cursor e altri agenti) in un assistente per
l'allenamento costruito su un **modello di gioco 1-4-2-3-1 posizionale**.

È pensata per chi allena prime squadre dilettanti, **dalla Terza Categoria alla Serie D**, e
per chi lavora nel **settore giovanile**: allenatori che di solito hanno **due o tre sedute a
settimana**, poco tempo e giocatori che vengono al campo dopo il lavoro. Serve anche alle
**squadre professionistiche** (Serie C, B, A) che si allenano **cinque volte a settimana con la
doppia**.

La metodologia è tratta dal libro in uscita dell'allenatore UEFA A Andrea Bussone,
*Il modello di gioco. Costruire, allenare e verificare l'identità di gioco nel calcio dilettantistico*.

### Cosa fa la skill

- **Progetta esercitazioni situazionali**: «prima la situazione, poi le domande», con le sei
  leve (spazio, numero di giocatori, porte e porticine, regole del punto, tempo, ripresa del gioco).
  Ogni scheda indica il **materiale** da preparare e una variante con **2 giocatori in meno o in più**.
- **Costruisce sedute e microcicli** a 2 o 3 sedute (dilettanti) o a 5 sedute con la doppia
  del mercoledì (professionisti), più la variante con il lunedì in campo e la settimana con la
  partita infrasettimanale, organizzati per dominante: tensione, durata, velocità.
- **Spiega il modello**: 2+4 / 3+2 in costruzione, 2-3-5 / 2-2-6 in attacco, 4-4-2 / 4-5-1 in
  difesa, l'alternativa 1-3-5-2, i 10 principi chiave, le coppie complementari, i segnali di
  pressione e il conteggio della preventiva.
- **Parla un linguaggio comune e preciso**: niente «muoviti» o «più intensità», ma quale
  spazio, chi e quando.
- **Fa al massimo 4 domande** prima di programmare (categoria, sedute a settimana, momento
  della partita, avversario o pressione). Se scrivi «procedi», usa valori predefiniti e li dichiara.
- **Si ricorda della tua squadra** se tieni un file facoltativo `squadra.md` (categoria, giorni
  di allenamento, campo, materiale, numeri abituali): meno domande ogni volta. Modello in
  [`assets/squadra.md`](skills/modello-di-gioco-4231/assets/squadra.md).
- **Disegna la mappa della stagione**: cosa insegnare e quando, passando allo strato successivo
  del modello solo quando il precedente tiene.
- **Trasforma l'ultima partita nel piano della settimana**: incolli pochi dati in due righe
  (dove avete perso palla, come avete preso gol, dove si è bloccata l'uscita, forma e assenze,
  sistema e pressione del prossimo avversario) e sceglie il problema della settimana, la
  risposta dell'1-4-2-3-1 (uscita a 2+4 o 3+2, segnali di pressione, conteggio della preventiva,
  formazione in base ai disponibili) e i giorni in cui allenarla. Lavora su quello che scrivi:
  non guarda video.
- **Risponde nella tua lingua** e chiude ogni scheda con il riferimento al libro.
- **Disegna ogni esercitazione su una lavagna tattica**: un SVG statico e una lavagna HTML
  interattiva per il tablet o lo schermo dello spogliatoio: giocatori trascinabili, un tasto
  per vedere un esempio di sviluppo dell'esercitazione (la palla segue i passaggi numerati e i
  giocatori fanno i loro movimenti) oppure un passo alla volta mentre lo spieghi, stampa e
  salvataggio in PNG. Funziona con il dito su tablet e telefono, annulla l'ultimo spostamento e
  fa scegliere il colore dei fratini di ogni squadra (rosso, blu, giallo fluo, verde, bianco,
  arancio, nero). Per una seduta o una settimana c'è anche una pagina unica da stampare con
  tutte le lavagne. I giocatori sono pallini senza sigle: la lavagna mostra cosa può succedere,
  mai chi è chi. I codici ruolo compaiono solo sulle lavagne che spiegano una disposizione o un
  principio.

La versione italiana della skill e dei file di riferimento, da leggere, è in
[`docs/it/`](docs/it/SKILL.md).

### Installazione

<a id="installa-claude-ai"></a>

#### claude.ai (web e app desktop): non serve programmare

1. Scarica [**`modello-di-gioco-4231-skill.zip`**](https://github.com/Boss19811/modello-di-gioco-4231/releases/latest/download/modello-di-gioco-4231-skill.zip)
   (link diretto all'ultima versione). Non scompattarlo. Dalla
   [pagina delle release](https://github.com/Boss19811/modello-di-gioco-4231/releases) il file è in
   fondo, sotto **Assets**: non prendere i due file «Source code».
2. In claude.ai attiva l'esecuzione del codice: **Impostazioni → Funzionalità → «Esecuzione del
   codice e creazione di file»** (nella nuova disposizione: «Crea e modifica file»). Nei piani
   Team ed Enterprise un amministratore abilita le skill in **Impostazioni dell'organizzazione →
   Plugin e skill**.
3. Clicca **Plugin** nella barra laterale (o vai su claude.ai/plugins) → **Aggiungi** →
   **Carica plugin** e scegli lo zip. Se nella barra laterale vedi ancora **Personalizza**:
   Personalizza → Skill → **+** → Crea skill → Carica una skill. Alla fine vedi la pagina del
   plugin con la scritta **Aggiunto** e la skill elencata dentro.
4. Clicca **Prova nella chat**, oppure apri una nuova chat, e chiedi una seduta. Con l'esecuzione del codice attiva, Claude può
   lanciare da solo lo script delle lavagne e darti i file `.svg` e `.html` da scaricare.

Disponibile nei piani Free, Pro, Max, Team ed Enterprise
([pagina di aiuto di Anthropic](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).
I nomi dei menu possono comparire in inglese.

#### Gemini e ChatGPT: non serve programmare

- [**Guida per Gemini**](docs/guides/gemini.md#italiano): carichi uno zip dedicato dal sito di
  Gemini (sedute, esercitazioni e settimane, senza le lavagne tattiche).
- [**Guida per ChatGPT**](docs/guides/chatgpt.md#italiano): carichi la skill, oppure crei un
  progetto con tre file se il tuo account non permette di caricare le skill.

#### Una riga con npx (Claude Code, Copilot, Cursor, Codex, Gemini CLI, OpenCode e altri)

Con [Node.js](https://nodejs.org) installato, lancia nella cartella del progetto:

```bash
npx skills add Boss19811/modello-di-gioco-4231
```

Chiede quali strumenti usi e copia la skill nella cartella giusta. Aggiungi `-g` per
installarla per tutti i tuoi progetti.

#### Plugin di Claude Code

```text
/plugin install modello-di-gioco-4231 --marketplace Boss19811/modello-di-gioco-4231
```

(Con versioni di Claude Code precedenti alla 2.1.275: `/plugin marketplace add Boss19811/modello-di-gioco-4231`,
poi `/plugin install modello-di-gioco-4231@modello-di-gioco`.)

#### Copia della cartella a mano

Scarica il repository da [github.com/Boss19811/modello-di-gioco-4231](https://github.com/Boss19811/modello-di-gioco-4231) (pulsante verde **Code** → *Download ZIP*, oppure `git clone`) e copia
la cartella **`skills/modello-di-gioco-4231/`** (tutta la cartella, non solo `SKILL.md`) nella
cartella delle skill del tuo strumento. Il nome della cartella deve restare `modello-di-gioco-4231`.

| Strumento | Progetto (solo questo progetto) | Personale (tutti i tuoi progetti) |
|---|---|---|
| **Claude Code** | `.claude/skills/modello-di-gioco-4231/` | `~/.claude/skills/modello-di-gioco-4231/` |
| **GitHub Copilot** (VS Code, CLI, agente cloud) | `.github/skills/modello-di-gioco-4231/` | `~/.copilot/skills/modello-di-gioco-4231/` |
| **Cursor** | `.cursor/skills/modello-di-gioco-4231/` | `~/.cursor/skills/modello-di-gioco-4231/` |
| **Codex** | `.agents/skills/modello-di-gioco-4231/` | `~/.agents/skills/modello-di-gioco-4231/` |
| **Gemini CLI** | `.gemini/skills/` o `.agents/skills/` | `~/.gemini/skills/` o `~/.agents/skills/` |
| **OpenCode** | `.opencode/skills/`, `.claude/skills/` o `.agents/skills/` | `~/.config/opencode/skills/` o `~/.agents/skills/` |
| **Amp** | `.agents/skills/` o `.claude/skills/` | `~/.config/agents/skills/` o `~/.agents/skills/` |

Esempio (macOS / Linux, installazione personale per Claude Code):

```bash
git clone https://github.com/Boss19811/modello-di-gioco-4231.git modello-di-gioco-4231
mkdir -p ~/.claude/skills
cp -r modello-di-gioco-4231/skills/modello-di-gioco-4231 ~/.claude/skills/
```

Note:
- **Una cartella per più strumenti**: Copilot, Cursor, OpenCode e Amp leggono anche
  `.claude/skills/`, e quasi tutti gli strumenti leggono `.agents/skills/`. Se nello stesso
  progetto usi più strumenti, basta una copia in `.agents/skills/` (o in `.claude/skills/` se
  non usi Codex e Gemini CLI).
- Dopo la copia riavvia l'agente (o apri una nuova chat). In Claude Code puoi anche
  richiamare la skill con `/modello-di-gioco-4231`.
- **Per le lavagne tattiche serve Python 3** (già presente su macOS e quasi tutti i Linux; su
  Windows si installa da python.org) e un agente che possa scrivere file nel progetto. Le
  lavagne vengono salvate nella cartella `lavagne/`. Senza Python la skill scrive comunque le
  schede e salva la descrizione delle lavagne, con il comando per disegnarle dopo.
- Percorsi verificati sulla documentazione ufficiale a dicembre 2026. Gli strumenti cambiano
  spesso: se un percorso non funziona, controlla la documentazione aggiornata.
- **Provata con** i modelli Claude (Claude Code e i test di comportamento in `evals/`). Gli altri
  strumenti leggono lo stesso formato aperto delle Agent Skills ma non sono ancora passati dai
  test: i riscontri sono benvenuti.

### Prompt pronti

**1. Una seduta situazionale**

```text
Alleno una squadra di Promozione e giochiamo con l'1-4-2-3-1. Contro le squadre che
difendono con un 4-4-2 a blocco medio il nostro trequartista non riceve mai girato tra le
linee e finiamo per crossare dalla trequarti. Preparami una seduta situazionale per il
giovedì. Ci alleniamo tre volte a settimana (martedì, giovedì e venerdì) e giochiamo la domenica.
```

La versione inglese di questo prompt ha prodotto
[`examples/01-situational-session-en.md`](examples/01-situational-session-en.md).

**2. Una settimana tipo a 3 allenamenti**

```text
Alleno una squadra di Eccellenza con l'1-4-2-3-1. Ci alleniamo martedì, giovedì e venerdì
e giochiamo la domenica. Domenica scorsa abbiamo preso due gol in contropiede dopo aver perso
palla nella loro metà campo. Il prossimo avversario gioca con due punte e un esterno molto
veloce che resta alto. Preparami la settimana tipo a 3 allenamenti.
```

Risultato: [`examples/02-settimana-3-sedute-it.md`](examples/02-settimana-3-sedute-it.md)

**3. Una settimana da professionisti: 5 sedute con la doppia del mercoledì**

```text
Alleno una squadra di Serie C con l'1-4-2-3-1. Ci alleniamo cinque volte a settimana, con la
doppia il mercoledì, e giochiamo la domenica. Domenica scorsa abbiamo pressato quasi sempre
senza aspettare il segnale e ci hanno superato la prima linea di pressione molte volte. Il
prossimo avversario costruisce con tre centrali e due mediani. Preparami la settimana.
```

Risultato: [`examples/03-settimana-professionisti-it.md`](examples/03-settimana-professionisti-it.md)

**4. Una seduta con le lavagne tattiche**

```text
Alleno una squadra di Eccellenza con l'1-4-2-3-1. Ci alleniamo martedì, giovedì e venerdì e
giochiamo la domenica. Contro le squadre che pressano alto con due punte facciamo fatica a
uscire dal basso. Preparami la seduta del giovedì con le lavagne tattiche delle esercitazioni,
e una lavagna che mostri come ci disponiamo in costruzione.
```

Risultato: [`examples/04-seduta-con-lavagne-it.md`](examples/04-seduta-con-lavagne-it.md), con le
lavagne in [`examples/lavagne/`](examples/lavagne/).

**5. La settimana dopo una partita, da pochi dati**

```text
Alleno una squadra di Promozione con l'1-4-2-3-1. Ci alleniamo martedì, giovedì e venerdì e
giochiamo la domenica. Preparami la settimana correttiva partendo dalla partita di domenica:
PARTITA: P 1-2 fuori | PP: fascia sinistra, nostra trequarti difensiva, ~8 | GS: 1) ripartenza dopo un nostro corner 2) cross dalla nostra destra | COSTRUZIONE: le loro 2 punte su centrali e P, abbiamo giocato lungo | FORMA: calati dopo il 60′; TD infortunato
AVV: 4-4-2 | PRESSIONE: alta, 2 punte, sui retropassaggi | COSTRUISCONO: lungo su una punta alta | PERICOLI: ala sinistra veloce che resta alta
```

Ogni campo è facoltativo e vanno bene anche le chiavi inglesi. Il formato è spiegato in
[`docs/it/references/analisi-partita-e-avversario.md`](docs/it/references/analisi-partita-e-avversario.md).

**6. Una mappa della stagione**

```text
Fammi la mappa della stagione: Prima Categoria, tre allenamenti a settimana, campionato da
settembre a maggio con la sosta di Natale. Partiamo da zero con l'1-4-2-3-1.
```

### Controlli di manutenzione

`python3 tools/check_repo.py` controlla: l'intestazione della skill; che la copia italiana in
`docs/it/` abbia gli stessi file e la stessa struttura (titoli, righe delle tabelle, blocchi di
codice) della skill inglese, così una modifica fatta da una parte sola viene segnalata; che ogni
lavagna di esempio si generi senza avvisi; che ogni risposta di esempio rispetti le regole della
skill; che i file del plugin e il changelog corrispondano alla versione della skill. GitHub lo
esegue a ogni push (scheda *Actions*), e un tag come `v1.6.0` pubblica una release con lo zip
per claude.ai.

`python3 tools/check_answer.py risposta.md` controlla una risposta salvata: riga finale, voci
della scheda, numeri al posto dei codici ruolo, una porta o una linea in ogni esercitazione,
leve, riga con 2 in meno / 2 in più, 3-4 domande da osservare, niente indicazioni vaghe.

**Test di comportamento**: `evals/` contiene 14 richieste di prova in italiano e inglese per
[`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) (usano il tuo piano Claude).
Lancia `claude plugin eval . --ablation none --runs 1` dalla cartella del repository; il test
delle lavagne richiede anche `--allow-tools Write "Bash(python3 *)"`. Anche lo script delle lavagne controlla da solo ogni lavagna e avvisa
se i pallini si sovrappongono, coprono un numero o una scritta, o non corrispondono alla scheda.

### Privacy, minori e salute

- Indica i giocatori per ruolo, numero, nome o iniziali. Non incollare dati sanitari, date di
  nascita o contatti, soprattutto dei minori, e non metterli in `squadra.md`.
- La skill non dà consigli medici: per dolori, infortuni o rientri rimanda allo staff medico e
  programma la seduta per gli altri giocatori.
- La skill non guarda partite o video: l'analisi della partita parte solo da quello che scrivi.
- Tutto resta nel tuo strumento di intelligenza artificiale: la skill non invia nulla.

### Da dove viene il metodo

- **Dal libro** (riassunto con parole nuove): il modello 1-4-2-3-1 e le sue disposizioni, i
  principi dei quattro momenti, il linguaggio comune, come si progetta un'esercitazione
  situazionale, le settimane a 3 e a 5 sedute.
- **Su quali idee si basa il libro**: le quattro fasi dell'azione, le intenzioni di squadra e
  individuali e i quattro criteri vengono da R. Verheijen e R. Marić, *Analysing Football*
  (Football Coach Evolution, 2024), che parte da *Football Theory* di J. Tamboer, e da
  R. Verheijen e M. Lucassen, *Designing Training Situations* (Football Coach Evolution, 2025).
  I quattro vantaggi sono le superiorità descritte da F. Seirul·lo. La settimana segue la
  periodizzazione tattica, come in J. Couto Reis, *La sustentabilidad del Morfociclo Patrón*
  (MC Sports, 2018). Il libro elenca le sue fonti capitolo per capitolo. Parole, esempi e lavagne
  sono dell'autore; nessuno di questi autori ha rivisto o approvato la skill.
- **Adattamenti della skill** (dichiarati sempre nelle risposte): la settimana a 2 sedute, i
  dettagli della doppia del mercoledì, l'input compatto della partita e i casi di assenza, la
  mappa della stagione, gli adattamenti per il settore giovanile, la riga del materiale e la
  variante con 2 in meno / 2 in più, la lavagna tattica.
- **Esclusivo del libro**: vedi sotto.

### Cosa non c'è nella skill

La skill riassume il metodo con parole nuove. Gli episodi «Dal campo», i casi studio, le
tabelle complete degli indicatori, la settimana a due sedute, la guida delle prime otto
settimane e il catalogo delle esercitazioni restano **esclusivi del libro**. Le esercitazioni che
la skill scrive sono originali, costruite con il metodo del libro.

### Licenza

© 2026 Andrea Bussone. Rilasciata con licenza
[Creative Commons Attribuzione-Non commerciale-Non opere derivate 4.0 Internazionale](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.it)
(vedi [`LICENSE`](LICENSE)). Puoi usare la skill e condividerla senza modifiche, per scopi non
commerciali, citando l'autore. Non puoi distribuirne versioni modificate. Le sedute e le
esercitazioni che la skill genera per la tua squadra puoi usarle liberamente in allenamento.

---

## Il Libro & L'Autore / About the Book & Author (Coming Soon)

**Andrea Bussone** è allenatore con licenza **UEFA A**. Ha fatto tutta la sua carriera nel
calcio dilettantistico, partendo dalla **Terza Categoria** fino alla **Serie D**: **cinque
promozioni** e **due Coppe Italia di Eccellenza del Lazio**. *Il modello di gioco* racconta il
modo di giocare e di allenare nato in quelle stagioni.

*Andrea Bussone is a **UEFA A** licensed coach. His whole career has been in amateur football,
from the lowest regional division (Terza Categoria) up to **Serie D**: **five promotions** and
**two Lazio Eccellenza Italian Cups**. "Il modello di gioco" sets out the way of playing and
training built over those seasons.*

- 📬 **Lista d'attesa & Anteprime gratuite (Substack)** / *Waiting list & free previews*:
  [substack.com/@boss1981](https://substack.com/@boss1981)
  Iscriviti per ricevere gli aggiornamenti sull'uscita del libro e gli estratti inediti.
  *Subscribe for launch updates and unpublished excerpts.*
- 💼 **Analisi tattiche e aggiornamenti professionali (LinkedIn)** / *Tactical analysis and professional updates*:
  [linkedin.com/in/andrea-bussone-b315338a](https://www.linkedin.com/in/andrea-bussone-b315338a)
- 📸 **Lavagne e pillole dal campo (Instagram)** / *Tactical boards and pitch-side tips*:
  [instagram.com/bussoneandrea](https://www.instagram.com/bussoneandrea)
- 👥 **Community e aggiornamenti (Facebook)** / *Community and updates*:
  [Andrea Bussone su Facebook](https://www.facebook.com/profile.php?id=100007534067269)
- ✉️ **Contatto diretto per società, clinic o editoria (Email)** / *Direct contact for clubs, clinics or publishers*:
  [andrea.bussone81@gmail.com](mailto:andrea.bussone81@gmail.com)
