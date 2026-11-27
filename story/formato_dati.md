# FORMATO DEI DATI (versione 2: condizioni `@if`, provata sui capitoli 3 e 5)

Documento di servizio. Descrive il formato testuale `.scn` con cui i capitoli entreranno nel motore, gli strumenti che lo producono, lo verificano e lo eseguono, e le regole di scrittura che lo rendono possibile.

## 1. Principio e strumenti

I capitoli restano **testo scritto per essere letto**. Il file `.scn` è derivato, scritto per essere letto da un programma. Le condizioni si scrivono nel capitolo come **commenti HTML** (invisibili alla lettura). Gli effetti stanno in un file JSON per capitolo.

```
chapter_NN.md  ──────┐   (testo + commenti <!-- @if ... -->)
chapter_NN.effects.json ┼─> story_to_scn.py ──> chapter_NN.scn ──> scn_check.py ──> scn_play.py
choice ids ───────────┘                                  (validatore)       (interprete di riferimento)
```

| Strumento | Cosa fa |
|-----------|---------|
| `tools/story_to_scn.py` | Converte un capitolo in `.scn`: scene, battute, scelte, esiti, taccuino, indizi, direttive `@if`, effetti dal JSON |
| `tools/scn_expr.py` | Parser e valutatore delle espressioni di condizione (usato da validatore e interprete) |
| `tools/scn_check.py` | Valida un `.scn`: blocchi bilanciati, sintassi delle condizioni, verbi e argomenti, variabili note (registro in `variabili.md`), nessun TODO |
| `tools/scn_play.py` | Esegue un `.scn` con uno stato iniziale e una serie di scelte, e stampa ciò che il giocatore vedrebbe. Implementazione di riferimento della semantica, in attesa dell'interprete C++ |

### Nomi dei tag (inglesi)

| Prima | Ora | Prima | Ora |
|-------|-----|-------|-----|
| `@capitolo` | `@chapter` | `@scelta` | `@choice` |
| `@scena` | `@scene` | `@fine_scelta` | `@end_choice` |
| `@luogo` | `@location` | `@registro` | `@ledger` |
| `@sezione` | `@section` | `@cambio_pg` | `@switch_character` |
| `@indizio` | `@clue` | `@meccanica` | `@design_note` |
| `@taccuino` | `@notebook` | `@dissolvenza` | `@fade` |
| `@riga` | `@entry` | `@fine` | `@end` |
| `@se` | `@if` | `@altrimenti_se` | `@elif` |
| `@altrimenti` | `@else` | `@fine_se` | `@end_if` |
| `@npc` | `@npc` | | |

Anche gli attributi e le chiavi legate alle condizioni sono in inglese: `se=` diventa `if=`, `nota=` diventa `note=`, e nel JSON degli effetti `{"se", "allora", "altrimenti"}` diventano `{"if", "then", "else"}`. Il commento nel capitolo per un'opzione condizionata è `<!-- if EXPR -->`.

Tutta la sintassi è ora in inglese: i verbi degli effetti (`relation`, `mood`, `debt`, `count`, `reset`), le azioni sui debiti (`open`, `pay`, `break`, `convert`, `weight`, `hidden`), le fazioni (`families`, `hawks`, `bugis`, `fleet`), i valori (`true`, `false`), le chiavi del JSON (`choices`, `ledger`, `scene_start`, `scene_end`, `if`, `then`, `else`) e i **nomi di tutte le variabili** (tabella in `story/nomi_variabili.md`). Restano in italiano soltanto i testi del gioco, i nomi dei personaggi e il Markdown dei capitoli, che è l'ingresso del convertitore.

### Convenzioni Markdown del capitolo (in inglese)

Il convertitore legge queste intestazioni e questi marcatori. Tutto il resto del capitolo è testo (battute, descrizioni, luoghi) e può restare in italiano.

| Elemento | Forma |
|----------|-------|
| Titolo del capitolo | `# CHAPTER 5: SECRETS` |
| Scena | `## SCENE 4: THE CHART HUT` (anche `## SCENE 4b: ...` e `### SCENE 1B: ...`) |
| Sezione dentro una scena | `### First question` |
| Note di gioco (il convertitore si ferma qui) | `## GAME NOTES` |
| Scelta | `**[CHOICE, titolo]**` seguita da `- **A. etichetta.** testo` |
| Esiti di una scelta | `*Outcome:*` seguito da `- **A: etichetta.** testo` |
| Ramo dopo una scelta (solo etichetta) | `**CASE A.**` |
| Indizio | `**[CLUE]** *testo*` e `**[CLUE, if B]** *testo*` |
| Voce del Registro | `**[LEDGER]** *testo*` |
| Taccuino di Yanez | `**[YANEZ'S NOTEBOOK]**` e `**[YANEZ'S NOTEBOOK, update]**` |
| Cambio di personaggio | `**[CHARACTER SWITCH: from here on you play Yanez.]**` e `**[CHARACTER SWITCH: back to Sandokan.]**` |
| Note di meccanica | `*[Mechanics: ...]*` e note tra parentesi `*(...)*` |
| Chiusure | `**FADE.**`, `**FADE TO BLACK.**`, `**END OF CHAPTER 5.**`, `**END.**` |
| Condizioni | commenti `<!-- @if ... -->`, `<!-- @elif ... -->`, `<!-- @else -->`, `<!-- @end_if -->`; `<!-- if EXPR -->` su una singola opzione |

**Restano in italiano nel capitolo** le indicazioni di luogo (`**INTERNO. CAPANNA DELLE CARTE. NOTTE.**`), i titoli delle scelte e le etichette descrittive delle varianti (`**[VARIANTE, pista falsa]**`), perché sono testo di gioco o note di lettura che il convertitore non interpreta.

## 2. Unità: la scena

Il motore carica **una scena alla volta**. Obiettivo: non più di 900 parole per scena (media attuale 560; il capitolo 5 ha scene da 510 parole in media). Le **varianti** diventano blocchi condizionali dentro la scena. Quando una scena supera 900 parole per le sole varianti, si divide.

## 3. Nodi

| Riga | Significato |
|------|-------------|
| `@chapter N "Titolo"` | Intestazione del file |
| `@scene N slug "Titolo"` | Inizio di scena |
| `@location TESTO` | Didascalia del luogo |
| `@section "Titolo"` | Sottotitolo dentro una scena (per esempio "Prima domanda") |
| `# testo` | Didascalia (azione, descrizione) |
| `NOME: testo` oppure `NOME (nota): testo` | Battuta |
| `@npc "Nome" "testo"` | Interlocutore facoltativo |
| `@clue "testo"` / `@clue if=B "testo"` | Voce nel taccuino; `if=B` vale se l'ultima scelta è stata B |
| `@notebook` e `@entry N "testo"` | Taccuino di Yanez: righe numerate |
| `@choice ID "titolo"` ... `@end_choice` | Blocco di scelta. Ogni opzione: `A "etichetta" [if="cond"] note="..."` seguita da effetti |
| `@ledger "testo"` | Voce nel Registro dei Debiti (effetti sotto) |
| `@switch_character nome` | Cambio di personaggio giocabile |
| `@design_note "testo"` | Nota di progetto, non mostrata al giocatore |
| `@fade`, `@end` | Chiusura |
| `! verbo args` | **Effetto** |

## 4. Effetti

| Verbo | Argomenti | Esempio |
|-------|-----------|---------|
| `set` | ID VALORE | `! set C5_Q1 A` (messo in automatico per ogni opzione) |
| `flag` | NAME VALUE | `! flag SENTRY_REMEMBERS true` |
| `relation` | PERSON DELTA | `! relation kirana -1` (tetto da -2 a +3) |
| `mood` | FACTION DELTA | `! mood hawks +1` (tetto da 0 a 4, partenza 2) |
| `debt` | Dn open WEIGHT [hidden] / pay / break / convert / weight DELTA | `! debt D17 open 2`, `! debt D1 weight +1` |
| `count` | COUNTER DELTA | `! count THREAD_BROKEN +1` |
| `reset` | COUNTER | `! reset THREAD_BROKEN` |

Persone ammesse: kirana, marianna, brooke, harcourt, sandokan, yanez, mak_tijah, hallam, ismail. Fazioni: families, hawks, bugis, fleet. Debiti: D1-D18. Stati di un debito: open, paid, broken, converted (e `absent` se non è mai stato aperto).

## 5. Condizioni

### Nel capitolo (Markdown)

```
<!-- @if C2_LEAD == B -->            apre un blocco
  ...testo, battute, scelte...
<!-- @elif C4_CHOICE == C --> ramo successivo
<!-- @else -->                   ramo finale
<!-- @end_if -->                      chiude il blocco
- **D. Confessare...** <!-- if C2_LEAD == B -->   opzione disponibile solo a condizione
```

I blocchi si possono annidare. I commenti non si vedono quando il testo è letto.

### Esiti dopo una scelta

Le righe `*Outcome:*` seguite da punti `- **A: etichetta.** testo` diventano automaticamente blocchi `@if ID == A`, con l'etichetta come `@design_note` (nota di progetto) e il testo come didascalia. Un esito che deve dipendere da una seconda condizione si scrive con un commento `<!-- if EXPR -->` in coda al punto (la condizione si somma con `and`).

### Effetti condizionali (nel JSON)

Un effetto è una stringa o un oggetto:

```json
{"if": "C2_LEAD == B", "then": ["count THREAD_CRACKED +1"], "else": []}
```

### Espressioni

```
expr    := and ('or' and)*
and     := not ('and' not)*
not     := 'not' not | atom
atom    := '(' expr ')'
         | NAME OP LITERAL           (NAME in A, B, C...; true/false; numeri)
         | NAME 'in' LITERAL (',' LITERAL)*
         | NAME                      (true se 'true' o un numero positivo)
         | 'relation' PERSON OP NUMBER
         | 'mood' FACTION OP NUMBER
         | 'debt' Dn '==' STATE      (open, paid, broken, converted)
OP      := '==' | '!=' | '>=' | '<=' | '>' | '<'
```

Esempi dal capitolo 5: `C2_LEAD != B`, `C5_Q2 == B and C2_LEAD == B`, `THREAD_BROKEN >= 1`.

## 6. Risultati dei pilota

| Misura | Capitolo 3 (v1) | Capitolo 5 (v2) |
|--------|-----------------|-----------------|
| Righe `.scn` | 216 | 292 |
| Scene | 7 | 6 |
| Scelte | 4 | 4 |
| Marcatori `<!-- -->` aggiunti al testo | 0 | 30 |
| Blocchi `@if` (direttive e esiti) | 0 | 19 (più 7 `@elif`) |
| Effetti (righe `!`) | 16 | 38 |
| Righe non riconosciute | 0 | 0 |
| TODO rimasti | 0 | 0 |
| Validatore | OK | OK (variabili controllate sul registro di `variabili.md`) |

### Prove di esecuzione (interprete di riferimento, capitolo 5)

| Percorso | Stato iniziale | Scelte | Esito verificato |
|----------|----------------|--------|------------------|
| 1. Base | Pulau Nyiur bruciato | Talpa, A, B, B | Tamar, nessun cedimento, chiusura "prende atto", Rapporto kirana +1, Umori falchi 1 |
| 2. Pista falsa | C2_LEAD = B | Assalto, B, B, C | Nenek Sari invece di Tamar, domanda "Celebes", 2 incrinature (una dall'effetto condizionato), chiusura "ultima domanda", flag TOMORROW_ACTIVE |
| 3. Harcourt rifiuta | C4_CHOICE = B | Rimandare, C, A, A | Tamar racconta il primo capitano, D17 aperta, D1 peso +1, chiusura "nasconde qualcosa"; l'opzione D non è disponibile |
| 4. Via di mezzo | C4_CHOICE = C | Assalto, A, C, B | Tamar: barche rotte e reti incenerite; Sandokan: "Sidik è morto di febbre"; cedimento da battuta |
| 5. Opzione condizionata | C2_LEAD = A | Q2 = D | L'opzione D è scartata e la scelta cade sulla prima disponibile |

Il capitolo 3 continua a funzionare con gli strumenti v2 (nessuna regressione).

### Incoerenze trovate dal test e corrette nel testo

- **Il capitolo 5 contraddiceva il capitolo 4.** La variante "Harcourt ha rifiutato" diceva che la *Vigilant* se ne andava senza sparare e che nessun superstite arrivava, mentre nel capitolo 4 il villaggio brucia comunque (lo incendia Beaumont). La variante ora racconta il rifiuto di Harcourt dalla bocca di Tamar, e Pulau Nyiur brucia lo stesso.
- **La via di mezzo (Harcourt rompe le barche, non le case) non aveva testo.** Ora Tamar e Sandokan hanno battute dedicate.

## 7. Limiti noti

- **Lo stato iniziale va fornito.** L'interprete di riferimento parte da uno stato vuoto: i debiti, i Rapporti e gli Umori dei capitoli precedenti vanno passati con `--state`, altrimenti `debt D1 weight +1` agisce su una voce `absent`. Nel motore lo stato sarà quello persistente del gioco.
- **I blocchi condizionali si annidano solo in modo semplice.** Le catene `@elif` funzionano; blocchi dentro opzioni di scelta vanno nel JSON come effetti condizionati.
- **I testi non sono localizzati.** Le battute sono in italiano nel file.
- **Il convertitore non traduce `[VARIANTE ...]` automaticamente.** Ogni variante va marcata con commenti nel capitolo: è un lavoro a mano (stima non misurata: poche decine di minuti per un capitolo con 10 varianti, da verificare sui capitoli 10-15).

## 8. Passi successivi

1. **Scrivere l'interprete C++** che legge un `.scn`, applica gli effetti a uno stato persistente e mostra le battute (la semantica è in `scn_play.py`).
2. **Convertire i capitoli 10-15**, i più densi di varianti (20-34 ciascuno), e misurare il tempo reale di marcatura.
3. **Collegare l'interprete a una scena 2.5D** (il capitolo 3 è la scelta naturale).
