# Analisi della partita e adattamento all'avversario

> Versione italiana da leggere di `skills/modello-di-gioco-4231/references/analisi-partita-e-avversario.md`.

## Indice
- Che cosa fa questo modulo
- L'input compatto
- Come leggere l'input
- Domande sull'avversario, momento per momento
- Dal sintomo alla soluzione
- Dall'input alla settimana correttiva
- Assenze, caratteristiche dei giocatori e rotazione (adattamento della skill)
- Formati di risposta

## Che cosa fa questo modulo

L'allenatore incolla pochi dati sull'ultima partita e sul prossimo avversario. La skill li
trasforma in una settimana correttiva: un problema da risolvere, la soluzione dell'1-4-2-3-1
che lo risolve e i giorni in cui si allena.

- **Il modello non cambia da una partita all'altra.** Cambiano solo i dettagli del piano:
  quale uscita, quale segnale di pressione, quanti restano in preventiva, chi gioca dove.
  Rifare il modello ogni settimana vorrebbe dire ripartire da zero con la squadra.
- La skill **non** guarda video e non calcola statistiche. Lavora solo con quello che scrive
  l'allenatore. Se un dato manca, dice che cosa ha ipotizzato.
- Il formato compatto qui sotto è un'idea di questa skill, non del libro.

## L'input compatto

Due righe: la nostra partita, poi il prossimo avversario. I campi sono separati da `|`. Vanno
bene le chiavi italiane o inglesi; i campi possono arrivare in qualsiasi ordine e ognuno si può
omettere.

```text
PARTITA: P 1-2 fuori | PP: fascia sinistra, nostra trequarti difensiva, ~8 | GS: 1) ripartenza dopo un nostro corner 2) cross dalla nostra destra | COSTRUZIONE: le loro 2 punte su centrali e P, abbiamo giocato lungo | FORMA: calati dopo il 60′; fuori TD (infortunato), PC (squalificato)
AVV: 4-4-2 | PRESSIONE: alta, 2 punte, sui retropassaggi | COSTRUISCONO: lungo su una punta alta, seconda palla | PERICOLI: ala sinistra veloce che resta alta; calci d'angolo
```

| Campo | Chiave EN | Chiave IT | Che cosa scrivere |
|---|---|---|---|
| Risultato | MATCH | PARTITA | Risultato, casa o trasferta, come si è mosso il punteggio |
| Palle perse | LOST | PP | Dove abbiamo perso più palloni: terzo di campo (nostro, centrale, loro) e corsia (fascia, mezzo spazio, centro), all'incirca quante volte |
| Gol subiti | CONCEDED | GS | Per ogni gol: il momento da cui è nato e la zona |
| Costruzione | BUILD-UP | COSTRUZIONE | Dove si è bloccata la nostra uscita e che cosa hanno fatto loro per fermarla |
| Forma e assenze | FITNESS | FORMA | Quando la squadra è calata, chi manca alla prossima, chi è stanco |
| Il loro sistema | OPP | AVV | Il loro schieramento (4-4-2, 4-3-3, difesa a tre…) |
| La loro pressione | PRESS | PRESSIONE | Quanto alta, con quanti, su quale segnale |
| La loro uscita | THEY BUILD | COSTRUISCONO | Corta dal portiere o lunga; con due o con tre dietro |
| I loro pericoli | THREATS | PERICOLI | I giocatori pericolosi per caratteristica (velocità, centimetri, rimessa lunga) e le palle inattive |

Corsie e lati si leggono sempre nella nostra direzione d'attacco: "fascia sinistra" è la nostra sinistra.

## Come leggere l'input

1. **Fatti, non aggettivi.** "Siamo stati molli" o "poca intensità" non sono fatti. Vanno
   tradotti in un momento e in una zona. Se non si riesce, fai una domanda oppure scegli la
   lettura più probabile e dichiarala.
2. **Chiedi poco.** Con almeno due dati sulla nostra partita o uno sull'avversario non chiedere
   nulla: scrivi le ipotesi in una riga. Con meno, al massimo 3 domande in un solo messaggio.
3. **Un problema a settimana.** Scegli l'**errore più alto**: quello che è costato gol o che è
   tornato più spesso, nel momento che fa più male. Al massimo un problema secondario, solo
   come dettaglio del venerdì o come leva nelle esercitazioni del giovedì.
4. **Tieni separate tre cause**: una lacuna del modello (la squadra non fa ancora quello che
   allena), una caratteristica del prossimo avversario, la forma o le assenze. Ognuna va in un
   punto diverso della settimana (vedi le tabelle sotto).
5. **Un episodio non fa tendenza.** Un solo gol nato da un solo errore va nel video e in una
   domanda al giocatore, non in tutta la settimana, a meno che ripeta un errore già visto.
6. **A parità decide la prossima partita.** Se due problemi pesano uguale, scegli quello che il
   prossimo avversario metterà in evidenza. Dichiara la scelta in una riga.

## Domande sull'avversario, momento per momento

Ogni loro momento è anche uno dei nostri: la loro uscita è la nostra pressione, la loro
pressione è la nostra uscita, quello che fanno quando perdono palla è la nostra ripartenza,
quello che fanno quando la recuperano è la nostra preventiva. Rispondi a quello che l'input
permette; il resto diventa "da osservare in partita".

| Il loro momento | Che cosa capire | Che cosa decide nel nostro piano |
|---|---|---|
| La loro costruzione | Partono corti dal portiere? Due o tre dietro? Quando vanno lunghi? | L'altezza del nostro 4-4-2, quale segnale aspettiamo, se la linea si prepara a scappare |
| La loro difesa organizzata | Quanti vengono sulla nostra prima linea? Seguono i nostri mediani? Blocco alto, medio o basso? | 2+4 o 3+2, terzo uomo e palla lunga come vie d'uscita, 2-3-5 o 2-2-6 nella loro metà campo |
| La loro transizione difensiva | Riaggrediscono subito o rientrano? Quanti restano dietro la palla? | La prima scelta dopo il recupero: profondità subito o un primo passaggio sicuro fuori dalla pressione |
| La loro transizione offensiva | Quanti restano alti quando difendono? C'è un esterno veloce che aspetta? | Il conto della nostra preventiva (2+2, 3+2, 4+2) e quanti attaccano |
| Palle inattive | Chi è alto? Chi le batte? Quanti dei loro restano fuori area? | Le marcature sulle loro palle inattive, la preventiva sulle nostre |

## Dal sintomo alla soluzione

Le soluzioni vengono dai contenuti del modello già presenti nella skill (`sistema-4231.md`,
`principi.md`). I giorni sono scritti per la partita di domenica: G+2 martedì, G+3 mercoledì
(settimana da 5 sedute), G+4 giovedì, G-2 venerdì, G-1 sabato.

| Sintomo nell'input | Prima cosa da verificare | Soluzione nell'1-4-2-3-1 | Dove nella settimana |
|---|---|---|---|
| Palle perse nel nostro terzo contro due punte che pressano | Il portiere fa l'uomo in più? I mediani si muovono prima della pressione? | 2+4: portiere e centrali fanno il 3 contro 2; i mediani aspettano dietro le loro punte e partono quando il portiere guarda il centrale | G+2 situazione semplice se è l'errore più alto; G+4 situazione di uscita contro due punte; G-2 tempi tra portiere e centrale |
| Palle perse nel nostro terzo contro tre giocatori in pressione | Costruiamo ancora con due dietro? | 3+2 con un mediano tra i centrali, oppure il terzino lontano stretto accanto a loro; portiere poco abile con i piedi: palla lunga e seconda palla | G+4 situazione contro tre; G-2 i tempi del mediano che scende |
| Uscita bloccata: i nostri mediani sempre marcati | Il giocatore marcato resta nella linea di passaggio che dovrebbe liberare? | Il marcato porta via il suo uomo; la palla va oltre con il terzo uomo; se sono tutti coperti, palla lunga e seconda palla con sei giocatori vicini | G+3 piccoli gruppi (settimana da 5 sedute); G+4 situazione con pressione orientata sull'uomo |
| Palle perse nel terzo centrale, al centro | Chi riceve si guarda intorno prima? Riceve rivolto verso la propria porta? | Ricezione a mezzo giro, terzo uomo quando è marcato, passaggi in diagonale; consolidare quando la profondità è chiusa | G+2 o G+3 con pochi giocatori; G+4 situazione di sviluppo |
| Gol subiti in ripartenza dopo una palla persa in attacco | La preventiva era contata sui loro attaccanti alti, più uno? | Rifare il conto per il prossimo avversario (un esterno veloce che aspetta conta come una punta); riaggressione solo con tre compagni entro circa 10 m | G+4 situazione d'attacco con preventiva contata; G-2 posizioni di chi resta in preventiva |
| Gol subiti dopo una nostra palla inattiva | Quanti sono rimasti fuori area per la loro ripartenza? | Preventiva sulle palle inattive contata come su azione: i loro rimasti alti, più uno | G-2 palle inattive |
| Palle lunghe alle spalle della nostra linea | La linea è salita con palla scoperta? | Regola della linea: sale con palla coperta; con palla scoperta si ferma, poi scappa quando chi ha palla carica il calcio | G+3 o G+4 situazione difensiva con lanci permessi |
| La nostra pressione superata con facilità | Siamo andati senza segnale, o con la squadra lunga? | Pressione solo sui quattro segnali e con la squadra corta; corse curve che chiudono il passaggio interno | G+4 partita a tema; G-2 i segnali delle due punte |
| Molti cross subiti da una fascia | L'ala rientra sulla linea dei centrocampisti? Il terzino resta da solo contro la loro ala? | Blocco 4-4-2 con l'ala sulla linea di centrocampo; il terzino lontano e l'altro mediano stringono; temporeggiare, non buttarsi | G+4 situazione difensiva su quella fascia |
| Possesso ma niente occasioni contro un blocco basso | Quanti nell'ultima linea? In area arriviamo o aspettiamo? | 2-3-5 con cinque nell'ultima linea; 2-2-6 solo con palla stabile nella loro metà campo e una loro punta alta; palla arretrata dal fondo | G+4 situazione d'attacco nella loro metà campo |
| Poche ripartenze dopo il recupero | Chi recupera palla sa già chi sta correndo? | Prima la profondità, se c'è; i quattro davanti partono, almeno due restano sotto la linea della palla | G+4 transizioni dentro ogni esercitazione; G-2 esercitazione di rapidità |
| Squadra calata dopo il 60′ | È forma fisica, o rotazione e carico? | Non è un problema tattico: la durata del giovedì a blocchi con recuperi brevi e ritmo partita, cambi decisi prima, dal 60′ pressione solo sui segnali più chiari | G+4 durata; regole di carico nella settimana |

## Dall'input alla settimana correttiva

1. **Lettura della partita** (tre righe, prima della settimana): che cosa è successo, l'errore
   più alto, una o due caratteristiche chiave dell'avversario.
2. **Principio della settimana** = la soluzione dell'errore più alto. Se il ciclo di quattro
   settimane prevedeva un altro momento, per questa settimana il ciclo cede il passo: dillo.
3. **Collocalo nella settimana** (3 sedute: martedì, giovedì, venerdì; con 5 sedute si
   aggiungono mercoledì e sabato):

| Giorno | Che cosa entra | Come |
|---|---|---|
| Martedì (G+2) | La nostra ultima partita, non il prossimo avversario | Clip video sull'errore più alto; lo stesso errore come situazione semplice con poca opposizione; le solite regole per chi ha giocato più di 60′ |
| Mercoledì (G+3), settimana da 5 sedute | Il problema alla scala di reparto e piccolo gruppo | Pochi giocatori, circa 150 m² a testa; corregge il gioco, senza fermarlo |
| Giovedì (G+4) | Il piano per tutta la squadra | Situazione della settimana nella zona in cui nasce il problema, poi una partita a tema in cui una squadra gioca con lo schieramento e il modo di pressare o di uscire del prossimo avversario |
| Venerdì (G-2) | Dettagli di coppia e individuali | Poca opposizione, serie brevi; palle inattive tratte dall'input; piano gara 15-20′ |
| Sabato (G-1), settimana da 5 sedute | Ripasso | Piano gara e palle inattive con esercitazioni semplici |

4. **Stesse esercitazioni, una leva.** Tieni le esercitazioni che la squadra conosce e cambia
   una leva per portare dentro l'avversario: quanti pressano, dove pressano, come escono. Non
   inventare un'esercitazione nuova per ogni avversario.
5. **Scheda della partita a tema.** Descrivi il modo di giocare dell'avversario come schieramento
   e regole di una delle due squadre (es. "chi difende pressa con due punte in un 4-4-2 e parte su
   ogni retropassaggio"). Solo numeri: non scrivere mai chi imita quale avversario.
6. **Che cosa verificare alla prossima partita**: due o tre domande sì/no legate all'errore più
   alto (es. "Il portiere ha servito il centrale libero quando la loro punta si è sbilanciata?").

## Assenze, caratteristiche dei giocatori e rotazione (adattamento della skill)

> Il libro dà il principio "si cambia il compito, non il principio" e la tabella di adattamento è in
> `sistema-4231.md`. I casi qui sotto lo applicano all'input della partita: sono un adattamento
> costruito da questa skill. Dillo quando li usi.

| Assenza o caratteristica | Effetto sul piano |
|---|---|
| Portiere di riserva, o portiere poco abile con i piedi | Niente costruzione dentro l'area; l'uomo in più arriva da un mediano che scende (3+2), oppure palla lunga e seconda palla |
| Manca un centrale, chi lo sostituisce è lento | La linea sale solo con palla coperta; il portiere resta fuori dai pali per coprire lo spazio alle spalle |
| Manca un terzino, nessun sostituto naturale | Gioca lì un centrale, che resta nella linea dietro della preventiva; oppure l'1-3-5-2 se le ali sanno difendere 1 contro 1 |
| Manca un mediano | Chi lo sostituisce tiene prima di tutto il compito di preventiva; l'altro mediano sceglie quando entrare in attacco |
| Manca la punta | Scegli per caratteristica: se il sostituto viene incontro, il trequartista attacca la profondità; se non tiene palla, lanci nello spazio, non sui piedi |
| Un'ala veloce disponibile | Resta larga e alta; in transizione offensiva prima la profondità; sul suo lato il terzino gioca dentro (uno largo, uno dentro) |
| Diversi giocatori stanchi (due partite intere di fila, poco sonno, turni di lavoro) | Blocco più basso, pressione solo sui segnali più chiari, cambi decisi in settimana |
| Giovani obbligatori (regole del campionato) | Decidi prima i loro ruoli, poi adatta i compiti; controlla il comunicato ufficiale ogni stagione |

**Rotazione in base ai disponibili**: decidi entro il giovedì la probabile formazione, così la
partita a tema si gioca con chi partirà titolare. Chi entrerà dalla panchina allena gli stessi
compiti il venerdì. Settore giovanile: stesso ragionamento con carichi prudenti; infortuni e
rientro in campo spettano allo staff qualificato.

## Formati di risposta

**Settimana correttiva** (input dopo la partita):
1. Lettura della partita in tre righe; poi una riga di ipotesi se mancavano dei campi.
2. L'intestazione e la tabella della settimana come al solito (`settimana-dilettanti.md` o `settimana-professionisti.md`).
3. Schede: una per ogni situazione, blocco di tensione, partita a tema ed esercitazione di rapidità, come in ogni settimana (SKILL.md, sezione 7).
4. Una riga su assenze e rotazione, poi che cosa verificare alla prossima partita.
5. La riga di chiusura obbligatoria, una volta, alla fine.

**Contromosse contro un avversario** (nessun dato sulla partita, solo l'avversario):
1. Una riga per momento dalla tabella dell'avversario: "Loro … → noi …", usando solo le
   soluzioni del modello.
2. Quale esercitazione della settimana porta ogni contromossa (giovedì o venerdì), con la scheda se richiesta.
3. Questo piano è una scheda: termina con la riga di chiusura obbligatoria.
