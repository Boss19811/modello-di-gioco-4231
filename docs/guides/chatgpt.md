# Use the skill in ChatGPT

[English](#english) · [Italiano](#italiano)

## English

There are two ways, depending on your account. No programming is needed. Use a computer.

**Which one is yours?** Open [chatgpt.com](https://chatgpt.com) and look for **Plugins** → **Skills**
in the sidebar, with an option to upload from your computer.

- **You have it:** use way A. OpenAI's help page lists Business, Enterprise, Healthcare and Edu
  accounts; in a workspace, an administrator may have to allow uploads.
- **You don't:** use way B, a project. It works with personal accounts, including Free.

The steps follow OpenAI's help pages and other published guides of late 2026 and have not been tested
on a real account yet. Button names may change or appear in your language. If something differs,
[tell us](https://github.com/Boss19811/modello-di-gioco-4231/issues/new/choose).

### Way A: upload the skill

1. Download [`modello-di-gioco-4231-skill.zip`](https://github.com/Boss19811/modello-di-gioco-4231/releases/latest/download/modello-di-gioco-4231-skill.zip).
   Do not unzip it.
2. Open **Plugins** → **Skills**, click **Add** (or **Create**) → **Upload from your computer** and
   choose the zip.
3. Wait for ChatGPT's safety check. If it says **Needs Review** or **Blocked**, read the note or
   ask your administrator.
4. Open a new chat, type `@`, choose the skill and paste the request in "Try it" below.

### Way B: create a project

1. Download [`modello-4231-chatgpt.zip`](https://github.com/Boss19811/modello-di-gioco-4231/raw/main/docs/guides/modello-4231-chatgpt.zip)
   and unzip it. It contains three files: `1-rules.md`, `2-method.md` and `lavagna.py`.
2. In ChatGPT click **New project** in the sidebar and call it "Game model 1-4-2-3-1".
3. Add the three files to the project. `lavagna.py` is only for the tactical boards.
4. Open the project's **•••** menu → **Project settings** and paste this into the instructions:

```text
You are my football coaching assistant for a 1-4-2-3-1.
Before you answer, read 1-rules.md and follow it exactly. When it names another file, read the
part with that name in 2-method.md. Do not answer from general knowledge when the files cover
the topic.
Drill cards: use all the fields of the card in 1-rules.md, with numbers only, and never say who
does what.
End every card, session or week with the mandatory closing line in 1-rules.md.
If I ask for tactical boards, follow the part lavagna-tattica.md and run lavagna.py.
Reply in the language I write in.
```

5. Start a chat **inside the project**: outside it, ChatGPT does not see the files.

A project is not a real skill: ChatGPT consults the files but may skip a rule. If it does, write
"Read 1-rules.md again and correct the answer".

### Try it

```text
I coach a senior amateur team and we play a 1-4-2-3-1. We train on Tuesday, Thursday and Friday
and play on Sunday. Our next opponent presses high with two strikers. Prepare Thursday's
session on building out from the back.
```

It is working if every drill card has the equipment, one easier and one harder lever and the
version with 2 fewer or 2 more players, and if the answer ends with the line that names the book.

### Tactical boards

Ask: "Draw the tactical board of each drill with lavagna.py and give me the files." If ChatGPT
cannot find the program, attach `lavagna.py` to the chat. If no files arrive, the written session
is still complete.

### If something goes wrong

| What you see | What to do |
|---|---|
| The project refuses more files | Free projects hold 5 files: the three above are enough |
| You reached the upload limit | Free accounts have a daily limit: try again the next day |
| The answer is generic | Check that the chat is inside the project and that the instructions are saved |
| The closing line or some fields are missing | Write "Read 1-rules.md again and correct the answer" |

**To update:** download the new version. In way A upload the skill again; in way B replace the files.

**Privacy:** do not write players' full names, contact details or health information, above all
for minors. Use the role or the shirt number.

Sources: OpenAI, [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and
[Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

---

## Italiano

Ci sono due strade, a seconda del tuo account. Non serve programmare. Usa un computer.

**Qual è la tua?** Apri [chatgpt.com](https://chatgpt.com) e cerca **Plugins** → **Skills** nella
barra laterale, con la possibilità di caricare dal computer.

- **Ce l'hai:** usa la strada A. La pagina di aiuto di OpenAI indica gli account Business,
  Enterprise, Healthcare ed Edu; in un account di lavoro può servire il permesso dell'amministratore.
- **Non ce l'hai:** usa la strada B, un progetto. Funziona con gli account personali, anche gratuiti.

I passaggi seguono le pagine di aiuto di OpenAI e altre guide pubblicate a fine 2026 e non sono ancora
stati provati in un account vero. I nomi dei pulsanti possono cambiare o comparire in italiano. Se
qualcosa è diverso, [segnalacelo](https://github.com/Boss19811/modello-di-gioco-4231/issues/new/choose).

### Strada A: carica la skill

1. Scarica [`modello-di-gioco-4231-skill.zip`](https://github.com/Boss19811/modello-di-gioco-4231/releases/latest/download/modello-di-gioco-4231-skill.zip).
   Non scompattarlo.
2. Apri **Plugins** → **Skills**, clicca **Add** (o **Create**) → **Upload from your computer** e
   scegli lo zip.
3. Aspetta il controllo di sicurezza di ChatGPT. Se compare **Needs Review** o **Blocked**, leggi la
   nota o chiedi all'amministratore.
4. Apri una nuova chat, scrivi `@`, scegli la skill e incolla la richiesta che trovi in «Provala».

### Strada B: crea un progetto

1. Scarica [`modello-4231-chatgpt.zip`](https://github.com/Boss19811/modello-di-gioco-4231/raw/main/docs/guides/modello-4231-chatgpt.zip)
   e scompattalo. Contiene tre file: `1-rules.md`, `2-method.md` e `lavagna.py`.
2. In ChatGPT clicca **New project** nella barra laterale e chiamalo «Modello di gioco 1-4-2-3-1».
3. Aggiungi i tre file al progetto. `lavagna.py` serve solo per le lavagne tattiche.
4. Apri il menu **•••** del progetto → **Project settings** e incolla questo nelle istruzioni:

```text
Sei il mio assistente per allenare una squadra di calcio con l'1-4-2-3-1.
Prima di rispondere leggi 1-rules.md e seguilo alla lettera. Quando nomina un altro file, leggi la
parte con quel nome in 2-method.md. Non rispondere con conoscenze generali se i file trattano
l'argomento.
Schede delle esercitazioni: usa tutti i campi della scheda di 1-rules.md, con i nomi italiani,
solo numeri di giocatori, e non spiegare mai chi fa cosa.
Chiudi ogni scheda, seduta o settimana con la riga finale obbligatoria di 1-rules.md.
Se chiedo le lavagne tattiche, segui la parte lavagna-tattica.md ed esegui lavagna.py.
Rispondi nella lingua in cui scrivo.
```

5. Apri una chat **dentro il progetto**: fuori, ChatGPT non vede i file.

Un progetto non è una vera skill: ChatGPT consulta i file ma può saltare una regola. Se succede,
scrivi «Rileggi 1-rules.md e correggi la risposta».

### Provala

```text
Alleno una prima squadra dilettante e giochiamo con l'1-4-2-3-1. Ci alleniamo martedì, giovedì e
venerdì e giochiamo la domenica. Il prossimo avversario pressa alto con due punte. Preparami la
seduta di giovedì sulla costruzione dal basso.
```

Sta funzionando se ogni scheda ha il materiale, una leva più facile e una più difficile e la
versione con 2 giocatori in meno o in più, e se la risposta finisce con la riga che cita il libro.

### Lavagne tattiche

Chiedi: «Disegna la lavagna tattica di ogni esercitazione con lavagna.py e dammi i file». Se ChatGPT
non trova il programma, allega `lavagna.py` alla chat. Se i file non arrivano, la seduta scritta
resta completa.

### Se qualcosa non va

| Cosa vedi | Cosa fare |
|---|---|
| Il progetto non accetta altri file | I progetti gratuiti tengono 5 file: i tre indicati bastano |
| Hai raggiunto il limite di caricamenti | Gli account gratuiti hanno un limite giornaliero: riprova il giorno dopo |
| La risposta è generica | Controlla che la chat sia dentro il progetto e che le istruzioni siano salvate |
| Mancano la riga finale o alcuni campi | Scrivi «Rileggi 1-rules.md e correggi la risposta» |

**Per aggiornare:** scarica la nuova versione. Con la strada A ricarica la skill; con la strada B
sostituisci i file.

**Privacy:** non scrivere nomi completi, contatti o informazioni sulla salute dei giocatori,
soprattutto se minorenni. Usa il ruolo o il numero di maglia.

Fonti: OpenAI, [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) e
[Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).
