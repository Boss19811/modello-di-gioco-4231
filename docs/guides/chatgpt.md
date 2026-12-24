# Use the skill in ChatGPT

[English](#english) · [Italiano](#italiano)

## English

There are two ways, depending on your account. No programming is needed. Use a computer.

**Which one is yours?** Open [chatgpt.com](https://chatgpt.com), sign in and click **Plugins** in the
sidebar, then the **Skills** tab.

- **You can upload a skill there:** use way A. OpenAI's help page lists Business, Enterprise,
  Healthcare and Edu accounts; in a workspace, an administrator may have to allow uploads.
- **It says that skills are not available for this account:** use way B, a project. This is what
  a free account shows.

**What was tested:** way B, on 24 December 2026, with a free account and ChatGPT in Italian: the
project, two sessions and the tactical boards. After the test we only emptied the example team in
`2-method.md`, which ChatGPT had taken for the real one. Way A follows OpenAI's help pages and has
not been tested yet. The English button names may differ slightly: if something is not as described,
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
2. In the ChatGPT sidebar move the mouse over **Projects** and click **+**. Call the project
   "Game model 1-4-2-3-1" and click **Create project**.
3. In the project open the **Sources** tab, click **Add source** → **Upload file** and choose the
   three files together. **Check that the three names appear in the list.** If the list stays
   empty, drag the files onto that page.
4. Click the project's **•••** menu → **Project settings** → **Instructions** → **Edit**, paste this
   and click **Save**:

```text
You are my football coaching assistant for a 1-4-2-3-1.
Before you answer, read 1-rules.md and follow it exactly. When it names another file, read the
part with that name in 2-method.md. Do not answer from general knowledge when the files cover
the topic.
Drill cards: use all the fields of the card in 1-rules.md, with numbers only, and never say who
does what.
End every card, session or week with the mandatory closing line in 1-rules.md.
If I ask for tactical boards, follow the part lavagna-tattica.md and run lavagna.py.
The part squadra.md is only a template to fill in, it does not describe my team: use only the
data I write in the chat and, if some are missing, state the assumptions you make.
Reply in the language I write in.
```

5. Optional: in the same settings, **Library access** is on. Turn it off if you want ChatGPT to use
   only these three files and not the other files you have uploaded to your account.
6. Start a chat **inside the project**: outside it, ChatGPT does not see the files.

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
A full session took about three minutes in our test: let ChatGPT finish.

ChatGPT assumes 20 outfield players, 2 goalkeepers and a full-size pitch if you do not say
otherwise: add your numbers, your pitch and your equipment to the request. Read the session before
you take it to the pitch: ChatGPT can get a number or a rule wrong. In our test, for example, "2 more"
players gave 12 a side.

### Tactical boards

ChatGPT may draw them on its own. If it does not, ask: "Draw the tactical board of each drill with
lavagna.py and give me the files."

The boards are the files listed **at the bottom of the answer**, two for each drill. Click one to
open it next to the chat:

- `.svg` is the still picture;
- `.html` is the interactive board: move the players, play the example, save or print it.

If you see small photos or drawings next to the links in the text, ignore them: they come from the
web, not from the skill. If ChatGPT cannot find the program, attach `lavagna.py` to the chat. If no
files arrive, the written session is still complete.

### If something goes wrong

| What you see | What to do |
|---|---|
| The project refuses more files | Free projects hold 5 files: the three above are enough |
| You reached the upload limit | Free accounts have a daily limit: try again the next day |
| The answer is generic | Check that the chat is inside the project, that the three files are in **Sources** and that the instructions are saved |
| It describes a team that is not yours | Check that the instructions are complete and write your team's data in the request |
| The closing line or some fields are missing | Write "Read 1-rules.md again and correct the answer" |

**To update:** download the new version. In way A upload the skill again; in way B replace the files.

**Privacy:** do not write players' full names, contact details or health information, above all
for minors. Use the role or the shirt number.

Sources: our test and OpenAI's pages [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and
[Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

---

## Italiano

Ci sono due strade, a seconda del tuo account. Non serve programmare. Usa un computer.

**Qual è la tua?** Apri [chatgpt.com](https://chatgpt.com), accedi e clicca **Plugin** nella barra
laterale, poi la scheda **Skill**.

- **Puoi caricare una skill:** usa la strada A. La pagina di aiuto di OpenAI indica gli account
  Business, Enterprise, Healthcare ed Edu; in un account di lavoro può servire il permesso
  dell'amministratore.
- **Leggi «Le skill non sono disponibili per questo account»:** usa la strada B, un progetto. È
  quello che compare con un account gratuito.

**Che cosa è stato provato:** la strada B, il 24 dicembre 2026, con un account gratuito e ChatGPT in
italiano: il progetto, due sedute e le lavagne tattiche. Dopo la prova abbiamo solo svuotato la
squadra di esempio in `2-method.md`, che ChatGPT aveva preso per quella vera. La strada A segue le
pagine di aiuto di OpenAI e non è ancora stata provata. I nomi dei pulsanti possono cambiare: se qualcosa è diverso,
[segnalacelo](https://github.com/Boss19811/modello-di-gioco-4231/issues/new/choose).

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
2. Nella barra laterale di ChatGPT passa il mouse su **Progetti** e clicca **+**. Chiama il progetto
   «Modello di gioco 1-4-2-3-1» e clicca **Crea progetto**.
3. Nel progetto apri la scheda **Fonti**, clicca **Aggiungi fonte** → **Carica file** e scegli i tre
   file insieme. **Controlla che i tre nomi compaiano nell'elenco.** Se l'elenco resta vuoto,
   trascina i file su quella pagina.
4. Clicca il menu **•••** del progetto → **Impostazioni progetto** → **Istruzioni** → **Modifica**,
   incolla questo e clicca **Salva**:

```text
Sei il mio assistente per allenare una squadra di calcio con l'1-4-2-3-1.
Prima di rispondere leggi 1-rules.md e seguilo alla lettera. Quando nomina un altro file, leggi la
parte con quel nome in 2-method.md. Non rispondere con conoscenze generali se i file trattano
l'argomento.
Schede delle esercitazioni: usa tutti i campi della scheda di 1-rules.md, con i nomi italiani,
solo numeri di giocatori, e non spiegare mai chi fa cosa.
Chiudi ogni scheda, seduta o settimana con la riga finale obbligatoria di 1-rules.md.
Se chiedo le lavagne tattiche, segui la parte lavagna-tattica.md ed esegui lavagna.py.
La parte squadra.md è solo un modello da compilare, non descrive la mia squadra: usa solo i dati
che scrivo io in chat e, se te ne mancano, dichiara le ipotesi che fai.
Rispondi nella lingua in cui scrivo.
```

5. Facoltativo: nelle stesse impostazioni **Accesso alla libreria** è attivo. Spegnilo se vuoi che
   ChatGPT usi solo questi tre file e non gli altri che hai caricato nel tuo account.
6. Apri una chat **dentro il progetto**: fuori, ChatGPT non vede i file.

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
Nella nostra prova una seduta completa ha richiesto circa tre minuti: lascia finire ChatGPT.

Se non dici altro, ChatGPT ipotizza 20 giocatori di movimento, 2 portieri e un campo regolamentare:
aggiungi alla richiesta i tuoi numeri, il tuo campo e il tuo materiale. Rileggi la seduta prima di
portarla in campo: ChatGPT può sbagliare un numero o una regola. Nella nostra prova, per esempio,
«2 in più» ha dato 12 giocatori per parte.

### Lavagne tattiche

ChatGPT può disegnarle da solo. Se non lo fa, chiedi: «Disegna la lavagna tattica di ogni
esercitazione con lavagna.py e dammi i file».

Le lavagne sono i file elencati **in fondo alla risposta**, due per ogni esercitazione. Cliccane uno
per aprirlo accanto alla chat:

- `.svg` è l'immagine ferma;
- `.html` è la lavagna interattiva: sposti i giocatori, guardi l'esempio animato, salvi o stampi.

Se vedi piccole foto o disegni accanto ai link nel testo, ignorali: arrivano dal web, non dalla skill.
Se ChatGPT non trova il programma, allega `lavagna.py` alla chat. Se i file non arrivano, la seduta
scritta resta completa.

### Se qualcosa non va

| Cosa vedi | Cosa fare |
|---|---|
| Il progetto non accetta altri file | I progetti gratuiti tengono 5 file: i tre indicati bastano |
| Hai raggiunto il limite di caricamenti | Gli account gratuiti hanno un limite giornaliero: riprova il giorno dopo |
| La risposta è generica | Controlla che la chat sia dentro il progetto, che i tre file siano in **Fonti** e che le istruzioni siano salvate |
| Descrive una squadra che non è la tua | Controlla che le istruzioni siano complete e scrivi i dati della tua squadra nella richiesta |
| Mancano la riga finale o alcuni campi | Scrivi «Rileggi 1-rules.md e correggi la risposta» |

**Per aggiornare:** scarica la nuova versione. Con la strada A ricarica la skill; con la strada B
sostituisci i file.

**Privacy:** non scrivere nomi completi, contatti o informazioni sulla salute dei giocatori,
soprattutto se minorenni. Usa il ruolo o il numero di maglia.

Fonti: la nostra prova e le pagine di OpenAI [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) e
[Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).
