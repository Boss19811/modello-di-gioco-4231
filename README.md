[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC_BY--NC--ND_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)

# Modello di gioco 1-4-2-3-1 – Agent Skill for football coaches

![A tactical board drawn by the skill: one example of how the drill develops, with the ball moving along the numbered passes and the players making their runs](docs/media/lavagna-animata-en.gif)

*Ask your AI agent for a session: it writes the drill cards and draws each one on an
animated tactical board.*

**[English](#english) · [Italiano](#italiano)**

---

<a id="english"></a>

## English

A free, open **Agent Skill** that turns your AI coding agent (Claude Code, GitHub Copilot,
Cursor) into a training assistant built around a **positional 1-4-2-3-1 game model**.

It is made for coaches of amateur first teams, from the lowest regional divisions
(Italian Terza Categoria) up to Serie D, and for youth coaches: people who usually have
**two or three sessions a week**, little time and real players with jobs. It also serves
**professional teams** (Serie C, B, A) that train **five times a week with a double session**.

The methodology comes from the forthcoming book by UEFA A coach Andrea Bussone,
*Il modello di gioco. Costruire, allenare e verificare l'1-4-2-3-1 nel calcio moderno*.

### What the skill does

- **Designs situational drills**: "situation first, then questions", with the six levers
  (space, number of players, goals and mini-goals, scoring rules, time, restart of play).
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
- **Replies in your language** (English or Italian) and ends every card with a reference to
  the book.
- **Draws every drill on a tactical board**: a static SVG and an interactive HTML board for
  the tablet or the dressing-room screen: drag the players, press play to watch one example of
  how the drill develops (the ball moves along the numbered passes and the players make their
  runs) or go one step at a time while you explain it, print it or save it as PNG. For a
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
├─ skills/modello-di-gioco-4231/   ← the skill to install
│  ├─ SKILL.md
│  ├─ scripts/lavagna.py           tactical board generator (Python 3, no extra packages)
│  └─ references/
│     ├─ sistema-4231.md
│     ├─ linguaggio-comune.md
│     ├─ principi.md
│     ├─ progettazione-esercitazioni.md
│     ├─ settimana-dilettanti.md
│     ├─ settimana-professionisti.md
│     ├─ codici-ruolo.md
│     └─ lavagna-tattica.md
├─ docs/it/                        Italian version of SKILL.md and references (reading only)
├─ docs/media/                     Animated boards shown in this README
├─ examples/                       Outputs generated with the skill
│  └─ lavagne/                     Boards of example 4 (.json, .svg, .html, index.html)
├─ tools/check_repo.py             Maintenance checks (see below)
└─ .github/workflows/check.yml     Runs the checks on GitHub at every push
```

### Installation

Download the repository from [github.com/Boss19811/modello-di-gioco-4231](https://github.com/Boss19811/modello-di-gioco-4231) (green **Code** button → *Download ZIP*, or `git clone`), then copy
the folder **`skills/modello-di-gioco-4231/`** (the whole folder, not only `SKILL.md`) into
the skills folder of your tool. The folder name must stay `modello-di-gioco-4231`.

| Tool | Project (only this project) | Personal (all your projects) |
|---|---|---|
| **Claude Code** | `.claude/skills/modello-di-gioco-4231/` | `~/.claude/skills/modello-di-gioco-4231/` |
| **GitHub Copilot** (VS Code, CLI, cloud agent) | `.github/skills/modello-di-gioco-4231/` | `~/.copilot/skills/modello-di-gioco-4231/` |
| **Cursor** | `.cursor/skills/modello-di-gioco-4231/` | `~/.cursor/skills/modello-di-gioco-4231/` |

Example (macOS / Linux, personal install for Claude Code):

```bash
git clone https://github.com/Boss19811/modello-di-gioco-4231.git modello-di-gioco-4231
mkdir -p ~/.claude/skills
cp -r modello-di-gioco-4231/skills/modello-di-gioco-4231 ~/.claude/skills/
```

Notes:
- **One folder for several tools**: Copilot also reads `.claude/skills/` and `.agents/skills/`
  in a project, and Cursor also reads `.claude/skills/` and `.agents/skills/`. If you use more
  than one tool in the same project, a single copy in `.claude/skills/` is enough.
- Restart the agent (or open a new chat) after copying. In Claude Code you can also call the
  skill directly with `/modello-di-gioco-4231`.
- **Tactical boards need Python 3** (already on macOS and most Linux systems; on Windows,
  install it from python.org) and an agent that can write files in your project. Boards are
  saved in a `lavagne/` folder. Without Python, the skill still writes the cards and saves the
  board descriptions, with the command to draw them later.
- Paths checked on the official documentation in December 2026:
  [Claude Code](https://code.claude.com/docs/en/skills),
  [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills),
  Cursor (cursor.com/docs/skills, which currently redirects to a new documentation domain).
  Tools change quickly: if a path does not work, check your tool's current docs.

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

### Maintenance checks

`python3 tools/check_repo.py` checks three things: the skill's frontmatter; that the Italian
copy in `docs/it/` has the same files and the same structure (headings, table rows, code
blocks) as the English skill, so a change made on one side only is caught; and that every
example board renders with no warnings. GitHub runs it at every push (the *Actions* tab).
The board script also checks each board by itself and prints a warning when dots overlap,
cover a number or a label, or do not match the card.

### What is not in the skill

The skill summarises the method in new words. The book's field stories, case studies,
complete indicator tables and its catalogue of drills stay **exclusive to the book**. The
drills the skill writes are new, built with the book's method.

### License

© 2026 Andrea Bussone. Released under
[Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International](https://creativecommons.org/licenses/by-nc-nd/4.0/)
(see [`LICENSE`](LICENSE)). You may use the skill and share it unchanged, for non-commercial
purposes, with credit to the author. Modified versions may not be distributed. The sessions
and drills the skill generates for your team are yours to use in training.

---

<a id="italiano"></a>

## Italiano

![Una lavagna tattica disegnata dalla skill: un esempio di sviluppo dell'esercitazione, con la palla che segue i passaggi numerati e i giocatori che fanno i loro movimenti](docs/media/lavagna-animata-it.gif)

*Chiedi una seduta al tuo agente di intelligenza artificiale: scrive le schede delle
esercitazioni e disegna ciascuna su una lavagna tattica animata.*

Una **Agent Skill** gratuita e aperta che trasforma il tuo agente di intelligenza artificiale
(Claude Code, GitHub Copilot, Cursor) in un assistente per l'allenamento costruito su un
**modello di gioco 1-4-2-3-1 posizionale**.

È pensata per chi allena prime squadre dilettanti, **dalla Terza Categoria alla Serie D**, e
per chi lavora nel **settore giovanile**: allenatori che di solito hanno **due o tre sedute a
settimana**, poco tempo e giocatori che vengono al campo dopo il lavoro. Serve anche alle
**squadre professionistiche** (Serie C, B, A) che si allenano **cinque volte a settimana con la
doppia**.

La metodologia è tratta dal libro in uscita dell'allenatore UEFA A Andrea Bussone,
*Il modello di gioco. Costruire, allenare e verificare l'1-4-2-3-1 nel calcio moderno*.

### Cosa fa la skill

- **Progetta esercitazioni situazionali**: «prima la situazione, poi le domande», con le sei
  leve (spazio, numero di giocatori, porte e porticine, regole del punto, tempo, ripresa del gioco).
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
- **Risponde nella tua lingua** e chiude ogni scheda con il riferimento al libro.
- **Disegna ogni esercitazione su una lavagna tattica**: un SVG statico e una lavagna HTML
  interattiva per il tablet o lo schermo dello spogliatoio: giocatori trascinabili, un tasto
  per vedere un esempio di sviluppo dell'esercitazione (la palla segue i passaggi numerati e i
  giocatori fanno i loro movimenti) oppure un passo alla volta mentre lo spieghi, stampa e
  salvataggio in PNG. Per una seduta o una settimana c'è anche una pagina unica da stampare con
  tutte le lavagne. I giocatori sono pallini senza sigle: la lavagna mostra cosa può succedere,
  mai chi è chi. I codici ruolo compaiono solo sulle lavagne che spiegano una disposizione o un
  principio.

La versione italiana della skill e dei file di riferimento, da leggere, è in
[`docs/it/`](docs/it/SKILL.md).

### Installazione

Scarica il repository da [github.com/Boss19811/modello-di-gioco-4231](https://github.com/Boss19811/modello-di-gioco-4231) (pulsante verde **Code** → *Download ZIP*, oppure `git clone`) e copia
la cartella **`skills/modello-di-gioco-4231/`** (tutta la cartella, non solo `SKILL.md`) nella
cartella delle skill del tuo strumento. Il nome della cartella deve restare `modello-di-gioco-4231`.

| Strumento | Progetto (solo questo progetto) | Personale (tutti i tuoi progetti) |
|---|---|---|
| **Claude Code** | `.claude/skills/modello-di-gioco-4231/` | `~/.claude/skills/modello-di-gioco-4231/` |
| **GitHub Copilot** (VS Code, CLI, agente cloud) | `.github/skills/modello-di-gioco-4231/` | `~/.copilot/skills/modello-di-gioco-4231/` |
| **Cursor** | `.cursor/skills/modello-di-gioco-4231/` | `~/.cursor/skills/modello-di-gioco-4231/` |

Esempio (macOS / Linux, installazione personale per Claude Code):

```bash
git clone https://github.com/Boss19811/modello-di-gioco-4231.git modello-di-gioco-4231
mkdir -p ~/.claude/skills
cp -r modello-di-gioco-4231/skills/modello-di-gioco-4231 ~/.claude/skills/
```

Note:
- **Una cartella per più strumenti**: Copilot legge anche `.claude/skills/` e `.agents/skills/`
  del progetto, e Cursor legge anche `.claude/skills/` e `.agents/skills/`. Se nello stesso
  progetto usi più strumenti, basta una copia in `.claude/skills/`.
- Dopo la copia riavvia l'agente (o apri una nuova chat). In Claude Code puoi anche
  richiamare la skill con `/modello-di-gioco-4231`.
- **Per le lavagne tattiche serve Python 3** (già presente su macOS e quasi tutti i Linux; su
  Windows si installa da python.org) e un agente che possa scrivere file nel progetto. Le
  lavagne vengono salvate nella cartella `lavagne/`. Senza Python la skill scrive comunque le
  schede e salva la descrizione delle lavagne, con il comando per disegnarle dopo.
- Percorsi verificati sulla documentazione ufficiale a dicembre 2026. Gli strumenti cambiano
  spesso: se un percorso non funziona, controlla la documentazione aggiornata.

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

### Controlli di manutenzione

`python3 tools/check_repo.py` controlla tre cose: l'intestazione della skill; che la copia
italiana in `docs/it/` abbia gli stessi file e la stessa struttura (titoli, righe delle
tabelle, blocchi di codice) della skill inglese, così una modifica fatta da una parte sola
viene segnalata; e che ogni lavagna di esempio si generi senza avvisi. GitHub lo esegue a ogni
push (scheda *Actions*). Anche lo script delle lavagne controlla da solo ogni lavagna e avvisa
se i pallini si sovrappongono, coprono un numero o una scritta, o non corrispondono alla scheda.

### Cosa non c'è nella skill

La skill riassume il metodo con parole nuove. Gli episodi «Dal campo», i casi studio, le
tabelle complete degli indicatori e il catalogo delle esercitazioni restano **esclusivi del
libro**. Le esercitazioni che la skill scrive sono nuove, costruite con il metodo del libro.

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
