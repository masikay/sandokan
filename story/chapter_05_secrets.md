# CHAPTER 5: SECRETS

Personaggi giocabili: **Sandokan** (scene 1, 2 e 6), **Yanez** (scene 3, 4 e 5). Modo di gioco: consiglio, dialogo a pressione, bugia sostenuta. Durata prevista: circa 40 minuti.

Obiettivo dichiarato di Sandokan: scoprire chi ha parlato.
Obiettivo dichiarato di Yanez: tornare a Mompracem e fare finta che niente sia cambiato.
Obiettivo reale di entrambi: non dover dire ad alta voce quello che sanno.

Nota di struttura: è il primo capitolo dell'atto II e il primo in cui il giocatore cambia lato a metà. Nella prima parte indossa i panni di Sandokan, che ha un'isola in collera e un sospetto che non vuole nominare. Nella seconda indossa quelli di Yanez, che sa esattamente cosa nascondere e deve decidere quanto. La tensione sta nella distanza tra ciò che Sandokan intuisce e ciò che Yanez crede di aver nascosto.

Il capitolo parte da come il giocatore ha chiuso il capitolo 4. Lo script è scritto per **Pulau Nyiur bruciato** (scelta A del capitolo 4). Le altre versioni sono marcate:
- **[VARIANTE, pista falsa]**: il villaggio bruciato è Kampung Batu Layar, innocente (il giocatore ha scelto B nella scena 4 del capitolo 2).
- **[VARIANTE, Harcourt ha rifiutato]**: Harcourt ha detto no e la *Vigilant* non ha sparato, ma un altro capitano, Beaumont, ha eseguito l'ordine (scelta B del capitolo 4). Il villaggio brucia lo stesso, e Tamar lo racconta.
- **[VARIANTE, via di mezzo]**: il villaggio non è bruciato, ma ha le barche rotte e le reti incenerite (scelta C del capitolo 4). Tamar e Sidik non muoiono per il fuoco: uno per febbre, l'altro per fame.

I marcatori `<!-- @if ... -->` nel testo sono direttive per il convertitore (vedi `story/formato_dati.md`): non si vedono quando il testo è letto.

Formato: sceneggiatura. **[CHOICE]** indica un punto in cui il giocatore decide.

Cronologia: sono passati dieci giorni dalla notte del *Meridian*. Il convoglio di riso rubato nel calendario del capitolo 3 parte tra cinque giorni. Yanez ha promesso di tornare in dieci.

---

## SCENE 1: THE PIER

**ESTERNO. MOLO DI MOMPRACEM. GIORNO.**

*Il cielo è bianco, senza vento. Una barca bugis entra nel porto a remi, bassa sull'acqua, con la vela ammainata. Dietro di lei ne viene un'altra, e un'altra ancora. Non portano merce. Portano gente.*

*SANDOKAN è fermo sul molo, con le braccia lungo i fianchi. Accanto a lui GIRO-BATOL, MAK TIJAH con le mani già sporche di unguento, KIRANA un passo indietro, come sempre. In fondo, RAMBAI, e dietro di lui una dozzina di Falchi che non hanno ricevuto l'ordine di venire.*

*Il giocatore ha controllo libero. Può avvicinarsi alle barche, parlare con i sopravvissuti, con Mak Tijah, con Giro-Batol, con Rambai. Nessuna conversazione è obbligatoria, ma una sola porta alla scena successiva: parlare con l'unico superstite che ha visto tutto.*

<!-- @if C2_LEAD != B -->
*Sul fondo della terza barca, steso su una stuoia, c'è un giovane con metà del viso fasciata. Respira a fatica. Mak Tijah si china su di lui.*

**MAK TIJAH**
(senza alzare lo sguardo)
Si chiama Tamar. Era uno dei due che avevamo mandato a Pulau Nyiur a guarire. L'altro, Sidik, non è arrivato.

*Sandokan s'inginocchia. Il ragazzo lo vede, e prova a mettersi a sedere.*

**TAMAR**
Capitano. Sono venuti all'alba.

**SANDOKAN**
Zitto. Respira.

**TAMAR**
Sapevano la casa. Sapevano quale. Non hanno cercato in nessun'altra. Sono entrati dal lato del mare, dove c'era la nostra stuoia. Non hanno chiesto niente a nessuno, capitano. Non c'era niente da chiedere.

<!-- @if C4_CHOICE == B -->
**TAMAR**
Il primo capitano non voleva. Ha detto di no, davanti a tutti. Lo hanno portato via dalla nave, e ne è venuto un altro. Quello ha acceso tutto.

**SANDOKAN**
Un inglese che dice di no.

**KIRANA**
Ti spaventa più di uno che dice di sì.

**SANDOKAN**
Sì. E a Pulau Nyiur sapevano comunque che eravamo lì.
<!-- @elif C4_CHOICE == C -->
**TAMAR**
Non hanno bruciato le case. Hanno rotto le barche e bruciato le reti. Sidik aveva la febbre: senza una barca per portarlo via, è morto il terzo giorno.
<!-- @end_if -->

*Sandokan resta immobile. Dietro di lui, nessuno parla.*

**SANDOKAN**
Chi sapeva che eravate lì?

**TAMAR**
(con fatica)
Voi. Il signor Yanez. Giro-Batol, che ci ha portati. Kirana, che ci ha mandato il medico bugis.

*Giro-Batol ha un movimento minimo: abbassa lo sguardo verso l'acqua. Un secondo dopo lo rialza. Nessuno, tranne il giocatore, se ne accorge.*

*Kirana non si muove. Ha ascoltato ogni parola, e ha fatto il suo conto.*
<!-- @else -->
**[VARIANTE, pista falsa]** *Non c'è nessun ferito della flotta. Nella terza barca c'è una vecchia seduta a prua, con un bambino addormentato in grembo e una pentola di rame annerita tra i piedi. Si chiama NENEK SARI, e viene da Kampung Batu Layar, in Celebes.*

**NENEK SARI**
Siete voi la Tigre?

**SANDOKAN**
Sì.

**NENEK SARI**
(senza rancore, quasi con curiosità)
Allora ditemi cosa avevamo fatto. Gli inglesi hanno detto che il nome era il vostro. Noi lo conoscevamo solo dai racconti dei marinai. Non abbiamo mai visto un pirata. Ho visto il fuoco.

*Sandokan non risponde. Non ci sono parole che reggano a quella domanda.*

<!-- @end_if -->

*Sandokan si rialza. Guarda il molo, le facce, le stuoie. Poi a bassa voce, a nessuno:*

**SANDOKAN**
Qualcuno ha parlato.

*Dietro di lui, Rambai ha già aperto la bocca.*

**FADE.**

---

## SCENE 2: THE HAWKS' COUNCIL

**INTERNO. CAPANNA DEL CONSIGLIO. SERA.**

*Una stanza lunga, con le finestre sbarrate dal caldo. Al centro, la grande mappa dell'arcipelago, che Sandokan non guarda da giorni. Sono presenti Rambai, Mak Tijah, Giro-Batol, Kirana, due capi delle famiglie, e, appoggiato alla parete, DAENG PAWE, il pilota bugis di Kirana: un uomo magro, di mezza età, con un orecchino di rame, che si tiene in disparte.*

**RAMBAI**
Tra cinque giorni il convoglio di riso lascia Singapore. Lo sappiamo da Labuan. Lo prendiamo, e gli inglesi tornano a casa a mani vuote.

**MAK TIJAH**
Il riso serve a mangiare. Non a vendicarsi.

**RAMBAI**
Il riso serve a chi ha la forza di prenderlo, Mak Tijah. Se non rispondiamo adesso, la prossima volta saranno loro a decidere quando e dove.

*Kirana, che non è stata invitata a parlare, parla.*

**KIRANA**
Prima di rispondere, bisogna capire a chi si risponde. Pulau Nyiur sapeva di noi. Chi lo diceva agli inglesi?

**RAMBAI**
(voltandosi, con la voce di chi ha aspettato questo momento)
Lo chiedi a noi? I bugis sanno sempre tutto, e lo vendono al mercato come pesce. Sulla banchina, quel giorno, c'era anche il tuo pilota.

*Tutti guardano Daeng Pawe. Lui non si muove. Aspetta che Kirana lo difenda, e lei lo fa con una sola frase.*

**KIRANA**
Daeng Pawe mi ha portato fuori da un'isola in fiamme quando avevo otto anni. Se è lui, ditemelo con una prova e lo consegno io.

*Silenzio. Tutti guardano Sandokan. È l'unico che può spezzare quella stanza.*

**[CHOICE, come rispondere al Consiglio]**
- **A. Assaltare il convoglio.** "Rambai ha ragione sul riso. Tra cinque giorni." Il calendario di Labuan serve a questo. I Falchi sono in piedi, le famiglie si guardano.
- **B. Rinunciare e cercare la talpa.** "Nessun colpo finché non so chi ha parlato." Rambai stringe i pugni, ma resta seduto.
- **C. Rimandare la decisione.** "Parlo prima con Yanez. Torna stasera." Nessuno è contento. Tutti si fidano di lui abbastanza da aspettare.

*(La scelta incide sulle fazioni di Mompracem e sul seguito, vedi le note a fine capitolo.)*

<!-- @if C5_COUNCIL == A -->
**CASE A.**

**RAMBAI**
(per la prima volta con il rispetto di prima)
Bene.

**MAK TIJAH**
Sandokan. Avremo il riso, e i morti che il riso costa.

**SANDOKAN**
Lo so.

<!-- @elif C5_COUNCIL == B -->
**CASE B.**

**RAMBAI**
E quanti altri devono arrivare in barca prima che tu ti decida?

**SANDOKAN**
Uno solo, se trovo chi ha parlato.

<!-- @elif C5_COUNCIL == C -->
**CASE C.**

**RAMBAI**
(con un mezzo sorriso, amaro)
Aspetti Yanez. Come sempre.

*Sandokan non risponde. Non c'è niente da difendere in quella frase.*
<!-- @end_if -->

*Il consiglio si scioglie. Kirana è l'ultima a uscire. Si ferma sulla soglia, senza voltarsi.*

**KIRANA**
Nessuno dei miei ha parlato. Ma Daeng Pawe è l'unico dei miei che sapeva di Pulau Nyiur. Se Yanez cerca un nome, quello è l'unico che gli porterò io stessa.

**SANDOKAN**
Perché me lo dici?

**KIRANA**
Perché è meglio che tu lo senta da me.

*Esce. Sandokan resta solo con la mappa. Al margine, dove la carta finisce, c'è l'inchiostro rosso di una vecchia rotta di Yanez. Sandokan la guarda a lungo. Fuori, si sente una vela scendere.*

**SANDOKAN**
(piano)
Eccolo.

**[CHARACTER SWITCH: from here on you play Yanez.]**

**FADE.**

---

## SCENE 3: THE RETURN

**ESTERNO. MOLO DI MOMPRACEM. SERA.**

*Una piccola barca da pesca, con la vela rattoppata, tocca il molo. YANEZ salta a terra con il cappello in mano, una borsa a tracolla e il sorriso che mette quando ha già capito che servirà.*

*Il molo è quasi vuoto. Le stuoie dei feriti sono state portate via, ma il legno è ancora bagnato. Sul bordo, qualcuno ha lasciato una pentola di rame annerita.*

*Yanez la guarda. Per un attimo, il sorriso si ferma. Poi ricomincia.*

*Giro-Batol lo aspetta in fondo al molo.*

**GIRO-BATOL**
Il capitano ti aspetta. È calmo.

**YANEZ**
Calmo è peggio.

**GIRO-BATOL**
Sì.

*Si ferma un secondo di più del necessario. Poi, a voce più bassa:*

**GIRO-BATOL**
Tamar è vivo. Ha chiesto di te. Non so perché.

*Yanez annuisce. Ha già capito perché.*

*Camminando verso la capanna delle carte, Yanez apre il taccuino. Il giocatore ha accesso alle sue annotazioni: quello che sa, e quello che non sa.*

**[YANEZ'S NOTEBOOK]**
*Il giocatore vede cinque righe, che aggiornerà durante la scena 4.*
1. **Hale è Harcourt.** (Solo Yanez lo sa.)
2. **La rotta è stata venduta.** Yanez sa a chi. Non l'ha ancora detto a nessuno.
3. **Ha dato a Hale una risposta sul villaggio.** (Cosa, dipende da ciò che il giocatore ha scelto nel capitolo 2.)
4. **Un ordine è partito.** Qualcuno ha detto agli inglesi dove cercare.
5. **Il vero informatore è ancora sconosciuto.**

*La riga 5 è l'unica che il giocatore non potrà chiudere in questo capitolo.*

*Yanez si ferma davanti alla porta. Si aggiusta il colletto. Entra.*

**FADE.**

---

## SCENE 4: THE CHART HUT

**INTERNO. CAPANNA DELLE CARTE. NOTTE.**

*Una lampada, un tavolo, la mappa. Sandokan è seduto, con la schiena dritta. Non si alza.*

**SANDOKAN**
Hai fatto in fretta.

**YANEZ**
Dieci giorni, come promesso. Sono un uomo di parola.

*Sandokan non sorride.*

<!-- @if C2_LEAD == B -->
**SANDOKAN**
Hanno bruciato Kampung Batu Layar. Una vecchia mi ha chiesto cosa avevano fatto. Ti hanno già detto.
<!-- @elif C4_CHOICE == C -->
**SANDOKAN**
Sidik è morto di febbre senza una barca per portarlo via, e Tamar ha le mani spaccate dalla fame. Ti hanno già detto.
<!-- @else -->
**SANDOKAN**
Sidik è morto a Pulau Nyiur, e Tamar ha mezza faccia bruciata. Ti hanno già detto.
<!-- @end_if -->

**YANEZ**
Giro-Batol mi ha accennato qualcosa sul molo.

**SANDOKAN**
Siediti.

*Yanez si siede. Il giocatore vede apparire il "FILO" a lato dello schermo: una linea sottile, tesa tra le sue mani. Ogni risposta la rafforza, la allenta o la tende troppo.*

*[Mechanics: il Filo non è un numero. Il giocatore lo percepisce dalle reazioni di Sandokan. Ogni risposta ha tre esiti possibili: **tiene**, **si incrina**, **cede**. Il totale determina come finisce la scena.]*

### First question

**SANDOKAN**
Cosa hai fatto a Singapore?

**[CHOICE, come rispondere]**
- **A. Il lavoro, solo il lavoro.** "Il capo scrivano ha cambiato il manifesto per ordine di qualcuno sopra di lui. Pell sapeva del carico. Non sono riuscito a vedere altro." Vero, e sufficiente a farlo parlare di altro.
- **B. Ammettere l'inglese, senza il nome.** "Ho conosciuto un vedovo, un funzionario in pensione, curioso. Mi ha chiesto di te." Una mezza verità, che si può smentire con una descrizione.
- **C. Dire che Singapore era chiusa.** "Non ho trovato niente. Sono tornato prima, per non perdere tempo." Una bugia secca, e Sandokan non ha mai creduto nelle bugie secche.

*Outcome:*
- **A: il Filo tiene.** Sandokan annuisce, annota.
- **B: il Filo si incrina.** Sandokan chiede il nome. Yanez risponde "Hale". Sandokan lo ripete, lento. Kirana avrà una descrizione entro una settimana, e ci arriverà.
- **C: il Filo cede.** Sandokan: "Dieci giorni per niente?" Yanez ride, e quella risata non gli riesce.

### Second question

<!-- @if C2_LEAD == B -->
**SANDOKAN**
Chi ha detto agli inglesi di Celebes?
<!-- @else -->
**SANDOKAN**
Chi sapeva di Pulau Nyiur?
<!-- @end_if -->

*Yanez non risponde subito. Sulla parete, il giocatore vede l'ombra della mano di Sandokan sulla mappa, ferma sul punto dove un'isola brucia.*

**[CHOICE, come rispondere]**
- **A. Indicare Daeng Pawe.** "Il pilota di Kirana. Era sulla banchina. Era l'unico dei bugis a sapere." Un nome già pronto, già mormorato nel consiglio. Costa meno di qualunque altra cosa. Un uomo innocente ne pagherà il prezzo.
- **B. Dividere la colpa.** "Non lo so, e non lo sai nemmeno tu. Abbiamo parlato tutti di troppo, in questi anni. Qualcuno di noi, qualche volta." Una frase che sembra onesta e non nomina nessuno.
- **C. Fare una battuta.** "Se ci penso bene, la colpa è del cuoco: sa sempre dove siamo." Il tono che ha salvato Yanez per vent'anni. Stasera, Sandokan non ride.
- **D. Confessare il depistaggio.** "Ho dato io il nome di Celebes a un inglese che mi faceva domande. Volevo tenerlo lontano da qui." Silenzio. "Non sapevo che avrebbero scelto quel villaggio. Non sapevo nemmeno che fosse un villaggio." Sandokan non si muove. Il Filo cede del tutto, ma è l'unica risposta vera della scena. Cambia ciò che Sandokan saprà di Yanez, e la voce D9 (vedi sotto). <!-- if C2_LEAD == B -->

*Outcome:*
- **A: il Filo tiene.** Sandokan non commenta, ma guarda a lungo la porta. D17 si apre (vedi sotto).
- **B: il Filo tiene.** Sandokan non commenta.
<!-- @if C5_Q2 == B and C2_LEAD == B -->
*Sandokan, dopo un momento:* "Un nome di Celebes non si dice per sbaglio. Lo si sceglie."
<!-- @end_if -->
- **C: il Filo cede.** "Non farlo," dice Sandokan. "Non con me, stasera." Yanez abbassa gli occhi per la prima volta in anni.
- **D: il Filo cede del tutto.** Sandokan non si muove. Il silenzio dura più di quanto Yanez avesse previsto. <!-- if C2_LEAD == B -->

### Third question

*Sandokan si alza. Cammina fino alla finestra. Non guarda Yanez.*

**SANDOKAN**
Mi hai mai mentito?

*Il giocatore capisce che questa non è una domanda sul villaggio. È la domanda che Sandokan non ha mai fatto, e che sta facendo adesso perché non può più non farla.*

**[CHOICE, ultima risposta]**
- **A. "No."** Una bugia piena, detta guardandolo. Se verrà scoperta, peserà di più.
- **B. "Non su ciò che riguarda Mompracem."** Tecnicamente discutibile, ma pronunciata con tutta la sincerità che Yanez ha.
- **C. "Chiedimelo domani."** Una promessa, non una risposta. Sandokan può accettarla o no.

*Outcome:*
- **A:** Sandokan si volta. Lo guarda. Poi, lentamente: "Ti credo." Il giocatore sa che non è vero.
- **B:** Sandokan resta sul silenzio più a lungo del dovuto. "Ho capito." Non aggiunge altro.
- **C:** Sandokan: "Domani." Una scadenza, non una concessione.

### Closing the scene

*[Mechanics: il risultato dipende da quante volte il Filo ha ceduto.]*

<!-- @if THREAD_BROKEN >= 1 -->
*Sandokan sa che Yanez nasconde qualcosa, e non sa cosa.*
<!-- @elif THREAD_CRACKED >= 2 -->
*Sandokan fa un'ultima domanda a bassa voce: "Se me lo dicessi adesso, cambierebbe qualcosa?" Yanez ha un secondo per dire la verità. Se non la dice, non c'è altra possibilità in questo capitolo.*
<!-- @else -->
*Sandokan prende atto e non insiste. Yanez ha mentito bene, e Sandokan ha scelto di non vedere. Il giocatore capisce che non è una vittoria.*
<!-- @end_if -->

*In ogni caso, prima di uscire, Sandokan gli dice: "Io vado con Kirana a Sulawesi. Tu tieni l'isola." Dopo un cedimento è anche una prova; negli altri casi è un segno di fiducia che Yanez non merita, e lo sa.*

*Sandokan esce. Yanez resta solo nella capanna. Sul tavolo è rimasta una pentola di rame annerita.*

**FADE.**

---

## SCENE 5: THE QUAY

**ESTERNO. MOLO. NOTTE.**

*Yanez esce dalla capanna. Fa pochi passi. Si appoggia a un palo.*

*Dall'ombra esce GIRO-BATOL, con una lanterna spenta.*

**GIRO-BATOL**
Ho sentito la voce. Non le parole.

**YANEZ**
Il capitano è in collera.

**GIRO-BATOL**
Il capitano ha paura. Non l'ho mai visto averne.

*Una pausa. Yanez lo guarda, e per un momento, tra i due, passa un pensiero che nessuno dei due nomina.*

**GIRO-BATOL**
(a bassa voce)
Se qualcuno qui ha parlato, Yanez. Non l'ha fatto per male.

**YANEZ**
(con attenzione)
Cosa vuoi dire?

**GIRO-BATOL**
Niente. Che se un uomo ha una famiglia lontana, e qualcuno gli dice che sanno dove si trova, cerca di mandare avanti le sue parole al posto giusto. Per non perdere quelli a cui tiene.

*Yanez resta in silenzio. Quel discorso è troppo preciso per essere casuale, ma non abbastanza per essere una confessione.*

**YANEZ**
Stai parlando di qualcuno?

**GIRO-BATOL**
Di nessuno. Buona notte.

*Si allontana. Yanez lo guarda finché scompare. Poi, per la prima volta in tutto il capitolo, apre la borsa. Dentro, avvolto in un panno, il disegno di Anne.*

*Lo guarda. Poi lo richiude, senza dire niente a nessuno.*

**[YANEZ'S NOTEBOOK, update]**
*La riga 5 si completa con una nuova annotazione, in grafia di Yanez:*
*"Il vero informatore è ancora sconosciuto. Forse non voleva fare del male."*

*Il giocatore non vede chi è. Il giocatore ha visto Giro-Batol abbassare gli occhi nella scena 1.*

**[CHARACTER SWITCH: back to Sandokan.]**

**FADE.**

---

## SCENE 6: THE DECK OF THE LANTERNS

**ESTERNO. PONTE DEL PRAU. ALBA.**

*Il* prau *di Kirana è pronto per partire. L'alba è lenta e senza vento. Sandokan sta sul ponte, con la moneta di Sarawak in una mano. Kirana controlla le corde.*

**KIRANA**
Hai dormito?

**SANDOKAN**
No.

**KIRANA**
Yanez?

**SANDOKAN**
Mente.

*Kirana smette di lavorare. Lo guarda.*

**KIRANA**
Su cosa?

**SANDOKAN**
Non lo so. Non ancora.

**KIRANA**
Lo sapevi anche prima.

**SANDOKAN**
Sì.

**KIRANA**
Perché non hai chiesto?

*Sandokan tace a lungo. La luce sale sul mare.*

**SANDOKAN**
Perché se chiedo, mi risponde. E poi devo decidere cosa farne.

*Kirana annuisce lentamente. Non è una risposta che approva, ma una che riconosce.*

**KIRANA**
Allora andiamo. A Sulawesi c'è qualcosa che devi vedere, prima di decidere altro.

**SANDOKAN**
Cosa?

**KIRANA**
Qualcosa che riguarda tuo padre.

*Sandokan alza gli occhi. Per la prima volta, è lui a non avere una risposta pronta.*

<!-- @if C5_COUNCIL == A -->
*Sul molo, mentre il* prau *si allontana, Rambai prepara le barche. Il convoglio parte tra quattro giorni. La flotta uscirà senza Sandokan.*

<!-- @elif C5_COUNCIL == B -->
*Sul molo, Giro-Batol ha l'ordine di sorvegliare chi parte e chi arriva. Daeng Pawe, seduto sul bordo di una barca, rammenda una rete senza guardare nessuno.*

<!-- @elif C5_COUNCIL == C -->
*Sul molo, i Falchi guardano la barca che parte. Nessuno ha ricevuto un ordine. Si sente.*
<!-- @end_if -->

*Il* prau *prende il largo. Sul molo, un ragazzo di Giro-Batol sale su una piccola barca bugis, con un messaggio sigillato "per la famiglia a Sulawesi". Sandokan lo ha autorizzato la sera prima, senza leggerlo.*

**END OF CHAPTER 5.**

---

## GAME NOTES

### Mechanics
- **Il consiglio** (scena 2) torna alle fazioni di Mompracem introdotte nel capitolo 1. Questa volta la decisione non distribuisce risorse, ma tempo: assalto, attesa, ricerca.
- **Il Filo** (scena 4) è la prima meccanica di inganno giocata dal lato di chi mente. Il giocatore non vede un punteggio, ma legge le reazioni di Sandokan e capisce da solo quando sta perdendo la presa.
- **Il Taccuino** (scena 3 e 5) raccoglie ciò che Yanez sa. Il giocatore, che ha visto Giro-Batol abbassare lo sguardo, sa più di quanto Yanez annoti. Serve a creare ironia drammatica: il giocatore vede che Yanez non vede.

### Debt Ledger: what opens or changes here
| Voce | Come cambia | Peso |
|------|-------------|------|
| **D1, Yanez deve a Sandokan la verità sulla rotta venduta** | Resta aperta. Se Yanez risponde "No" alla terza domanda (A), il peso sale di 1 (massimo 3): una bugia detta in faccia pesa più di un silenzio. | 1, o 2 con la bugia diretta |
| **D9, Yanez deve a Kampung Batu Layar** (solo pista falsa) | Se Yanez confessa il depistaggio (risposta D), D9 diventa nota a Sandokan. Non si paga così: resta aperta, ma non è più nascosta. | 3 |
| **D17, Yanez deve a Daeng Pawe e a Kirana l'accusa falsa** (nuova) | Si apre se Yanez indica Daeng Pawe (seconda domanda, A). Si paga ripulendone il nome prima del capitolo 15. Si rompe se Rambai agisce contro Daeng nel capitolo 10. | 2 |
| **D15, Sandokan deve a Giro-Batol la salvezza della sua famiglia** | Invariata. Il messaggio sigillato della scena 6 è un seme per il capitolo 15, non una voce nuova. | 2 |

### Relations (personal trust, separate from debts)
| Scelta | Effetto |
|--------|---------|
| **Kirana, se Yanez indica Daeng Pawe** | Kirana -1 al capitolo 7, quando lo scopre (Kirana ha già detto a Sandokan che era l'unico nome possibile: sarà lei a ricordarglielo). |
| **Kirana, se Sandokan sceglie B al consiglio (cercare la talpa)** | Kirana +1: ha chiesto una prova, e l'ha ottenuta. |
| **Mak Tijah, se Sandokan sceglie A al consiglio (assalto)** | Mak Tijah -1: il riso costa vite, e lo dirà nel capitolo 10. |

### Moods of Mompracem
| Scelta al consiglio | Famiglie | Falchi | Bugis | Flotta |
|---------------------|----------|--------|-------|--------|
| **A. Assalto** | 0 (riceveranno il riso, ma temono) | +1 | -1 | +1 |
| **B. Cercare la talpa** | +1 | -1 | +1 | 0 |
| **C. Rimandare** | 0 | -1 | 0 | 0 |

*Con A, il convoglio sarà assaltato fuori scena durante il capitolo 7. Pell saprà che il calendario è uscito dallo studio di Brooke, e lo userà nel capitolo 11.*

### What the player should take away
1. Yanez mente bene, e ogni bugia ha un costo che non paga subito.
2. Sandokan non è cieco: ha scelto di non vedere. È un'altra forma di scelta.
3. Il tradimento di Giro-Batol non ha un volto di cattiveria. Ha un volto di paura, e la cosa più inquietante è che il giocatore lo capisce.
4. Daeng Pawe è innocente, o almeno non è lui. L'accusa falsa è uno dei debiti più concreti del gioco.
5. Sandokan e Yanez sono arrivati a un punto in cui non possono più dirsi quello che pensano, e nessuno dei due sa come tornare indietro.

### Open threads for later chapters
- Il messaggio sigillato "per la famiglia a Sulawesi" (cap. 15).
- Daeng Pawe e l'accusa di Yanez (cap. 7, 10, 15).
- La frase di Giro-Batol: "Non l'ha fatto per male" (cap. 15).
- "Qualcosa che riguarda tuo padre" (cap. 7).
- Il convoglio di riso, se assaltato (cap. 7, 11).
- La scadenza "Domani" (se scelta, ricomparirà nel capitolo 9, sul prau, quando Sandokan chiede "come fai a saperlo?").
- Il nome "Hale" (se detto, Kirana avrà una descrizione entro il capitolo 7; collegamento con Harcourt nel capitolo 8).
