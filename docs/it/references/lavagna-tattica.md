# Lavagna tattica

> Versione italiana da leggere di `skills/modello-di-gioco-4231/references/lavagna-tattica.md`.

La skill può disegnare ogni esercitazione o principio su una lavagna tattica (campo, zone,
porte, giocatori, palla, frecce). L'agente scrive una breve descrizione in JSON e lancia lo
script incluso `scripts/lavagna.py` (Python 3, solo libreria standard), che produce due file
autonomi:

- `.svg`: la lavagna statica. Si apre in qualsiasi browser, in VS Code e Cursor, e su GitHub.
- `.html`: la lavagna interattiva, per il tablet o lo schermo dello spogliatoio. L'allenatore
  può trascinare i giocatori, guardare l'esempio animato (la palla segue i passaggi e i
  pallini fanno i loro movimenti), mostrarlo un passo alla volta per spiegarlo, nascondere le
  frecce, annullare l'ultimo spostamento o rimettere tutte le posizioni di partenza, stampare e
  salvare la lavagna in PNG o SVG. Il trascinamento funziona con il dito su tablet e telefono.
  Un selettore dà a ogni squadra il colore dei suoi fratini (rosso, blu, giallo fluo, verde,
  bianco, arancio, nero); una squadra che nella legenda ha il nome di un colore («Squadra blu»)
  prende il nuovo nome, e la lavagna avvisa se si sceglie rosso con verde, che molti giocatori
  non distinguono. Non serve la connessione.

Per una seduta o una settimana lo script scrive anche `lavagne/index.html`: tutte le lavagne
della risposta in una sola pagina, in ordine, pronte da stampare e portare al campo.

## Quando disegnare

- **Seduta o settimana**: una lavagna per ogni scheda (esercitazione, situazione, blocco di
  tensione, partita a tema, esercitazione di velocità). Niente lavagna per riscaldamento,
  partite libere finali, defaticamento e voci di una riga.
- **Singola esercitazione**: una lavagna.
- **Spiegazione di un principio o di una disposizione** (costruzione, preventiva, segnali di
  pressione, 2-3-5...): una lavagna quando aiuta a capire, o se l'utente la chiede.
- Si disegna solo se l'agente può scrivere file nella cartella dell'utente. In una chat senza
  accesso ai file, niente lavagne: lo si dice in una riga.

## Come

1. Un file JSON per lavagna nella cartella `lavagne/` (da creare), con nome
   `<nn>-<nome-breve>.json` (es. `lavagne/01-cambia-in-due.json`). Va bene anche un elenco
   JSON di più lavagne in un solo file: produce file numerati.
2. Dalla cartella di lavoro, una volta sola per tutte le lavagne della risposta:
   `python3 <cartella-skill>/scripts/lavagna.py "lavagne/*.json" --sheet="<titolo della seduta o settimana>"`
   (su Windows `py -3` o `python`; le virgolette lasciano il modello allo script, che lo
   espande da solo). `.svg` e `.html` di ogni lavagna vengono scritti accanto al suo JSON e
   `--sheet` aggiunge `lavagne/index.html`. Per una singola esercitazione si indica il suo file,
   senza `--sheet`.
3. Sotto ogni scheda, una riga con i percorsi:
   `**Lavagna:** lavagne/01-cambia-in-due.svg · lavagne/01-cambia-in-due.html (interattiva)`.
   Con il foglio, una riga prima della riga finale: `**Lavagne da stampare:** lavagne/index.html`.
4. Se Python non c'è, restano i file JSON e si dà all'utente il comando in una riga.
5. Se lo script segnala un errore o un `WARNING`, si corregge il JSON e si rilancia finché
   scrive `checks: OK, no warnings` (vedi «Controlli» sotto).
6. Quando l'utente chiede di cambiare una lavagna (spostare un giocatore, aggiungere un
   movimento, cambiare lo spazio), si modifica il suo JSON e si rilancia lo script. Mai
   modificare a mano l'SVG o l'HTML.

## Coordinate

Metri su un campo visto dall'alto, 105 × 68 se la lavagna non indica `pitch` (es. `[100, 60]`
quando l'allenatore dà le misure del suo campo). `x = 0` è la nostra linea di porta e
**attacchiamo da sinistra a destra**; `y = 0` è la linea laterale in alto, `y = 68` quella in
basso. Dischetto del centrocampo `[52.5, 34]`, loro rigore `[94, 34]`, loro porta `[105, 34]`. Con un `pitch` [L, W] diverso: dischetto del
centrocampo `[L/2, W/2]`, loro rigore `[L-11, W/2]`, loro porta `[L, W/2]`.
Fino a 2,5 m fuori dalle linee si disegna ancora: utile per un servitore sulla laterale.

Per un'esercitazione in uno spazio ridotto, lo spazio si colloca dove si trova sul campo vero
(regola 5 del metodo: spazi della partita) e si disegna come zona.

## Campi

| Campo | Contenuto |
|---|---|
| `kind` | `"drill"` (predefinito) per un'esercitazione, `"principle"` per un principio |
| `pitch` | `[lunghezza, larghezza]` in metri, predefinito `[105, 68]` |
| `title` | Nome della scheda o del principio |
| `subtitle` | Una riga: momento · numeri · spazio · serie (es. «Attacco organizzato · 7 c 6 + P · 52 × 68 m · 4 × 6′») |
| `view` | `"full"`, `"half-right"` (loro metà campo), `"half-left"` (nostra metà) o `[x0, y0, x1, y1]` |
| `areas` | `{"rect": [x0, y0, x1, y1], "label": "52 × 68 m", "color": "#ffe14d", "style": "dashed"/"solid"}` |
| `lines` | `{"from": [x, y], "to": [x, y], "label": "...", "style": "dashed"/"solid"}`: linee di zona o di fuorigioco, corridoi |
| `goals` | `{"at": [x, y], "width": 3, "type": "mini"/"goal", "orientation": "vertical"/"horizontal"}`: predefiniti: `type` "mini", `orientation` "vertical"; le due porte regolamentari ci sono sempre |
| `cones` | punti `[x, y]` |
| `players` | `{"team": "A"/"B"/"N"/"GK"/"S", "at": [x, y], "label": "..."}`. A blu, B giallo, N jolly (arancione), GK scuro, S allenatore o servitore (bianco) |
| `balls` | punti `[x, y]` (la palla si disegna accanto al giocatore in quel punto) |
| `arrows` | `{"type": "pass"/"run"/"dribble"/"shot", "from": [x, y], "to": [x, y], "via": [x, y], "label": "1", "step": 2}`: `via` curva la freccia; `step` dice quando si muove nell'animazione (vedi sotto) |
| `legend` | Nomi nella lingua dell'utente: `{"A": "Attacco (7)", "B": "Difesa (6)", "GK": "Portiere", "S": "Allenatore", "N": "Jolly", "mini": "Porticina", "cone": "Cinesino", "arrows": {"pass": "Percorso palla"}}` |
| `credit` | La riga finale obbligatoria, nella lingua dell'utente |
| `lang` | `"it"` o `"en"` per i pulsanti della lavagna interattiva (predefinito: dedotto da `credit`) |
| `expect` | Pallini per squadra come nella scheda, es. `{"A": 7, "B": 6, "GK": 1, "S": 1}`: lo script avvisa se la lavagna è diversa. Va sempre messo sulle lavagne delle esercitazioni |
| `react` | `false` tiene ferma nell'animazione la squadra senza palla (predefinito: reagisce, vedi sotto) |

## Lavagne delle esercitazioni (`"kind": "drill"`)

La regola dell'autore vale anche sulla lavagna: **niente compiti ruolo per ruolo, nessun «chi
interpreta quale avversario»**. La lavagna mostra cosa può succedere, mai chi è chi. La
lavagna di un'esercitazione mostra:

- lo spazio con le misure, porte, porticine, linee e cinesini;
- i giocatori come **pallini senza sigle**, un colore per squadra, nei numeri della scheda;
  le sole sigle ammesse sono `S` (allenatore o servitore) e `N` (jolly). Nella legenda ogni
  squadra si chiama con il suo colore o con quello che fa nell'esercitazione («Squadra blu»,
  «Attacco (7)»), mai come l'avversario o come la squadra che riproduce l'avversario;
- **un esempio di sviluppo del gioco**: da 2 a 4 passaggi numerati in ordine (0 per la
  ripresa dell'allenatore o del servitore, poi 1, 2, 3...; se riparte il portiere, si parte
  da 1), più al massimo 3 movimenti o conduzioni che rendono possibili quei passaggi (il
  pallino che si sposta nello spazio libero prima che arrivi la palla). Movimenti e
  conduzioni non hanno numero. In un'esercitazione di transizione il percorso può mostrare
  la palla persa: un passaggio finisce su un pallino dell'altra squadra e la numerazione
  prosegue con i passaggi di chi l'ha conquistata.

**Animazione.** La lavagna interattiva fa vedere l'esempio un passo alla volta. Ogni
passaggio o tiro è un passo, in ordine di numero. Un movimento o una conduzione sposta il
pallino che si trova nel suo punto `from` (entro 4 m), nel passo indicato da `step`: si dà il
numero del passaggio che prepara, così il pallino arriva nello spazio mentre la palla viaggia
(il `to` del passaggio va alla fine del movimento, circa 1,5 m prima). Senza `step`, il
movimento parte con il primo passaggio. Un pallino può muoversi due volte: il secondo
movimento parte da dove è finito il primo. La conduzione sposta la palla insieme al pallino.

**La squadra senza palla si muove da sola.** A ogni passo lo script fa scivolare il suo blocco
con la palla, manda il pallino più vicino verso chi la riceve e fa rientrare i pallini superati.
Non si scrive nulla per questo: niente frecce in più, niente sigle e nessun commento su questi
movimenti nella scheda. Le frecce della lavagna hanno sempre la precedenza (il pallino che deve
conquistare la palla è al suo posto quando la palla arriva) e i movimenti restano fuori dal
percorso della palla. Non contano fra i 3 movimenti. Seguono la direzione di gioco, quindi le
squadre vanno messe come in «Coordinate». La lavagna statica mostra le posizioni di partenza,
come prima.

Lo script fa rispettare la regola: con `kind` "drill" toglie le sigle dei giocatori (tranne S
e N) e i numeri di movimenti e conduzioni. La scheda scritta non cambia: dà sempre solo i
numeri.

## Lavagne dei principi (`"kind": "principle"`)

Per disposizioni e principi si usano i codici di `codici-ruolo.md` per i nostri giocatori
(inglesi nelle risposte in inglese, italiani in italiano) e le lettere generiche per gli
avversari. Tutti i tipi di freccia sono ammessi; bastano le poche che mostrano il principio
(al massimo 4-5). Zone e linee possono segnare corridoi, preventiva, zona di pressione.

## Controlli

Lo script controlla ogni lavagna, così anche un agente che non vede le immagini ha la stessa
sicurezza. Per ogni problema scrive una riga `WARNING` (su stderr):

- pallini a meno di 3 m l'uno dall'altro, o fuori dalla vista;
- il numero di una freccia, la scritta di una zona o di una linea coperti da un pallino;
- una freccia che finisce sotto un pallino, con la punta nascosta (va fermata circa 1,5 m prima);
- un movimento o una conduzione senza pallini entro 4 m dal punto di partenza (non
  sposterebbe nessuno);
- un numero di pallini per squadra diverso da `expect`;
- un titolo o un sottotitolo troppo lungo per la larghezza della lavagna.

Accorgimenti che evitano quasi tutti gli avvisi: le scritte di zone e linee stanno
nell'angolo in alto a sinistra della zona o all'inizio della linea, quindi i pallini vanno
tenuti a circa 3 m da lì; il numero di una freccia sta a metà, quindi un passaggio molto corto
lo mette su un pallino (allungarlo o curvarlo con `via`); nelle viste a metà campo o
personalizzate il sottotitolo va tenuto corto (circa 55 caratteri a metà campo).
Quando un'esercitazione si svolge su due o più campi uguali, se ne disegna uno, `expect` ha i
numeri di un campo e la scritta della zona dice «× 2». Un movimento con `"step": 0` parte con il
passaggio di ripresa «0».

Si corregge ogni avviso e si rilancia. `--check` fa solo i controlli; `--strict` esce con
codice 2 se ci sono avvisi. Poi si controlla ciò che lo script non vede:
- Titolo, sottotitolo e legenda nella lingua dell'utente; `credit` è la riga finale.
- Non si ridisegnano schemi del libro: ogni lavagna è nuova e nasce dalla scheda che illustra.

## Esempio (la scheda compilata di SKILL.md)

```json
{
 "kind": "drill",
 "title": "Cambia gioco in due passaggi",
 "subtitle": "Attacco organizzato · 7 contro 6 + P · 52 × 68 m · 4 × 6′",
 "view": "half-right",
 "areas": [{"rect": [52.5, 0, 105, 68], "label": "52 × 68 m"}],
 "goals": [{"at": [52.5, 17], "width": 3}, {"at": [52.5, 51], "width": 3}],
 "players": [
  {"team": "A", "at": [60, 34]},
  {"team": "A", "at": [66, 22]},
  {"team": "A", "at": [66, 46]},
  {"team": "A", "at": [82, 4]},
  {"team": "A", "at": [85, 24]},
  {"team": "A", "at": [88, 40]},
  {"team": "A", "at": [84, 63]},
  {"team": "B", "at": [90, 14]},
  {"team": "B", "at": [92, 27]},
  {"team": "B", "at": [92, 41]},
  {"team": "B", "at": [90, 54]},
  {"team": "B", "at": [78, 30]},
  {"team": "B", "at": [78, 44]},
  {"team": "GK", "at": [102.5, 34]},
  {"team": "S", "at": [66, 70.5], "label": "S"}
 ],
 "balls": [[66, 70.5]],
 "arrows": [
  {"type": "pass", "from": [66, 69], "to": [66, 47.5], "label": "0"},
  {"type": "pass", "from": [66, 46], "to": [60, 35.5], "label": "1"},
  {"type": "pass", "from": [60, 34], "to": [81, 5.5], "via": [68, 14], "label": "2"}
 ],
 "expect": {"A": 7, "B": 6, "GK": 1, "S": 1},
 "legend": {"A": "Attacco (7)", "B": "Difesa (6)", "GK": "Portiere", "S": "Allenatore", "mini": "Porticina", "arrows": {"pass": "Percorso palla"}},
 "credit": "Metodologia tratta dal libro in uscita \"Il modello di gioco. Costruire, allenare e verificare l'identità di gioco nel calcio dilettantistico\" di Andrea Bussone."
}
```

Le frecce finiscono circa 1,5 m prima del pallino che riceve, così la punta resta visibile.
