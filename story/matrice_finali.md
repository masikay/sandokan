# MATRICE DEI FINALI (versione 1, dopo il capitolo 13)

Documento di servizio. Dice, per ognuno dei quattro finali, quali variabili lo rendono possibile, quali lo bloccano, e cosa deve scrivere ciascun capitolo dell'atto III perché la matrice regga. Sostituisce le condizioni sparse nelle sezioni 8 e 9 del documento principale e nella sezione 9 di `variabili.md`.

**Come si legge.** Una variabile "strutturale" decide un finale. Una variabile "di relazione" (Rapporti e Umori) lo orienta o lo rende possibile. Una variabile "di colore" cambia solo un'immagine dell'epilogo e non compare qui.

---

## 1. Variabili di finale (le sole che contano)

| Sigla | Valori | Da dove nasce |
|-------|--------|---------------|
| **OFFER** | accettata / rifiutata / sospesa | C11_ANSWER. Se sospesa, si decide al capitolo 16. |
| **P1, prova del faro** | originale (2) / copia (1) / solo testimonianza (1) / nessuna (0) | LOG_POSSESSION e C12_LOG (chi la tiene: **H1**) |
| **H1, chi ha la prova del faro** | Sandokan / Harcourt / Brooke / Marianna (D10 aperta) / Pell (nessuno) | C12_LOG, C6_CONCESSION |
| **P2, prova contabile** | integro (2) / parziale, pagina strappata (1) / perduto (0) | LEDGER_A e PAGE |
| **H2, chi ha la prova contabile** | Sandokan / Harcourt (condiviso) / Pell (perduto) | C13_CLASH |
| **PELL_ORDER** | sì (+1) / no (0) | C13_ARRIVAL = B |
| **TESTIMONI** | Crane vivo e ha parlato / Kitto vivo / Marianna che ha letto il registro | C1_CRANE, C11 scena 5, C12 |
| **D1, D4** | pagata / aperta / rotta | C9, C13 |
| **D3, D5** | convertita / aperta / rotta | C8, C13 |
| **D10, D12, D13** | pagata / aperta / rotta | C6, C7, C10, C12 |
| **D2, D17** | non rotta / rotta | C9, C10 |
| **Umori (Famiglie, Falchi)** | numero 0-4, soglia: entrambe >= 1 e somma >= 3 | sezione 6 di `variabili.md` |
| **Harcourt verso Sandokan, Sandokan verso Harcourt** | numero | sezione 5 |
| **Brooke verso Sandokan, Marianna verso Brooke** | numero | sezione 5 |
| **Sandokan verso Yanez** | numero | sezione 5 |
| **RELATION_BROKEN** | rotta / ferita aperta | C12_CONVERSATION |

---

## 2. Il modello delle prove

Le due prove, ciascuna da sola, sono smentibili. Insieme inchiodano Pell. Per avere un finale che fa cadere la Compagnia (La Tigre o Il Capitano) la **forza della prova** deve essere almeno **4**, con P1 >= 1 e P2 >= 1.

**Forza = P1 + P2 + PELL_ORDER + (1 se esiste almeno un testimone che sta con chi tiene le prove).**

| P1 | Come si ottiene | Valore |
|----|-----------------|--------|
| originale | Marianna ha il taccuino e lo consegna | 2 |
| copia | Marianna ha copiato la pagina (smentibile da Pell) | 1 |
| testimonianza | Marianna ricorda, o Kitto testimonia (solo se Kitto vivo) | 1 |
| nessuna | Il cofanetto è partito per Singapore (C6_CONCESSION = A), e Kitto non è utilizzabile | 0 |

| P2 | Come si ottiene | Valore |
|----|-----------------|--------|
| integro | Il libro è salvo, la pagina "a perdere" è al suo posto | 2 |
| parziale | La pagina del carico è stata strappata (C13_PAGE = C): resta la prova delle armi, non quella del *Meridian* | 1 |
| perduto | Il libro è in mare (C13_CLASH = C o C13_APPROACH = B) | 0 |

**Combinazioni che raggiungono 4:**
- originale (2) + integro (2).
- copia (1) + integro (2) + un testimone (1).
- originale (2) + parziale (1) + ordine di Pell (1).
- testimonianza (1) + integro (2) + ordine di Pell (1).

**Combinazioni che non lo raggiungono, qualunque sia il resto:**
- P2 = perduto. Senza il libro, né La Tigre né Il Capitano.
- P1 = nessuna e nessun testimone utilizzabile.

**Regola di fusione (prove divise).** Se H1 e H2 non coincidono, al capitolo 16 si apre una **scena di fusione** tra chi tiene l'una e chi tiene l'altra. Serve fiducia reciproca: Harcourt verso Sandokan >= 1 e Sandokan verso Harcourt >= 0. Se la fusione riesce, a decidere come usare le prove è chi le riceve: Sandokan con La Tigre, Harcourt con Il Capitano. Se Sandokan può scegliere a chi dare la sua metà, la sua scelta decide il finale.

---

## 3. Condizioni per finale

### 1. LA TIGRE
*Mompracem resiste. Sandokan rifiuta Brooke e usa le prove contro la Compagnia. Isola libera, isolata e povera.*

| Tipo | Condizione |
|------|-----------|
| **Necessarie** | OFFER = rifiutata (o sospesa, e Sandokan rifiuta al capitolo 16). Forza della prova >= 4 **nelle mani di Sandokan** (H1 e H2 = Sandokan, o fusione riuscita a suo favore). Mompracem unita: **Famiglie >= 1, Falchi >= 1 e Famiglie + Falchi >= 3** (soglia rivista dopo il conteggio, sezione 10). D5 non rotta e Harcourt verso Sandokan >= 0 (Harcourt non lo arresta). D2 non rotta. |
| **Favorevoli** | Bugis >= 2 (Kirana resta), Kirana verso Sandokan >= 0, D14 pagata o in promessa. |
| **Bloccanti** | OFFER = accettata. Prove sotto 4. Rambai staccato con Famiglie + Falchi sotto 3. Harcourt ostile (D5 rotta e Harcourt verso Sandokan < 0). |
| **Costo** | Gli ex alleati e i bugis si allontanano (Bugis scendono di 1 se D14 è ancora aperta). Marianna segue solo se RELATION_BROKEN = ferita aperta, e anche allora non restano insieme. |

### 2. LA VOLPE
*Yanez negozia l'accordo di Brooke. Mompracem diventa porto protetto. Sandokan è sovrano di nome.*

| Tipo | Condizione |
|------|-----------|
| **Necessarie** | OFFER = accettata, oppure sospesa e Sandokan accetta o delega a Yanez al capitolo 16. Delega possibile solo se **Sandokan verso Yanez >= 0** e D1 non rotta. Brooke verso Sandokan >= 1. Il registro del faro non è usato contro la Compagnia: H1 = Brooke o Pell, oppure chi lo tiene lo consegna a Brooke (o lo distrugge, Marianna per lealtà) nella scena finale. |
| **Favorevoli** | Credito di Brooke alto; clausola armi B o C (Pell non è furioso); Marianna verso Brooke >= 0 (può essere garante). |
| **Bloccanti** | Harcourt in possesso di tutte e due le prove e deciso a portarle in Parlamento (sarebbe Il Capitano). D13 rotta (Marianna rifiuta di essere garante: la Volpe resta, ma senza matrimonio). |
| **Costo** | Rambai e i Falchi si staccano (Falchi -2 già al capitolo 11). Panglima Ladi o un capo amico viene consegnato (se C11_CHIEFS = A o B). Se i registri sono distrutti da Brooke, la Compagnia non cade. |
| **Piano di riserva** | È il finale di default quando nessun altro è raggiungibile e Sandokan sceglie di accettare. |

### 3. IL CAPITANO
*Harcourt porta le due prove in Parlamento invece di consegnare Sandokan. La Compagnia cade. Harcourt è processato.*

| Tipo | Condizione |
|------|-----------|
| **Necessarie** | Forza della prova >= 4 **nelle mani di Harcourt** (H1 e H2 = Harcourt, o fusione a suo favore). Harcourt verso Sandokan >= 1 (non lo consegna). D5 non rotta. **Un testimone vivo e disposto:** Crane (D6 non rotta, C1_CRANE = A o B), oppure Marianna (D11 non rotta e Marianna verso Brooke <= 0 oppure D12 aperta con confessione di Brooke). |
| **Favorevoli** | HARCOURT_BREAK_WITH_NAVY (ha già sparato sulla *Halcyon*), PELL_ORDER, Kitto vivo, Reeve con lui. |
| **Bloccanti** | LEDGER perduto. D5 rotta con Harcourt verso Sandokan < 1. OFFER = accettata con Sandokan fedele a Brooke (il patto lo mette contro Harcourt). |
| **Costo** | Brooke deve rispondere dell'inchiesta (Rispetto di Brooke e Credito crollano). Marianna parte con Harcourt a Londra se la sua scelta (C12_LOG) era B, oppure se, nella scena di fusione, decide di testimoniare. Sandokan perde la copertura: nessuno lo caccia, nessuno lo difende. |

### 4. IL DEBITO (nascosto)
*I quattro protagonisti dichiarano il debito comune e lo pagano ciascuno con una rinuncia irreversibile. Brooke, solo, deve decidere se lasciarli andare.*

| Tipo | Condizione |
|------|-----------|
| **Necessarie** | **Almeno cinque** tra D1, D3, D4, D5, D10, D12, D13 pagate o convertite all'inizio del capitolo 16. **Nessuna** tra D1, D2, D3, D4, D5, D17 rotta. **D1 pagata prima che Pell la dica** (nel capitolo 14: C14_TELLS = A o C14_TRUTH = A; o già prima, nei capitoli 9 e 13). Yanez deve aver confessato prima che Pell lo faccia per lui. RELATION_BROKEN = ferita aperta. Harcourt verso Sandokan >= 1, Sandokan verso Yanez >= 0, Brooke verso Sandokan >= 1. D10 non rotta (qualcuno ha il registro del faro e non è Pell). |
| **Favorevoli** | OFFER sospesa (nessuna scelta già chiusa), D14 in promessa o pagata, Marianna verso Sandokan >= 0. |
| **Bloccanti** | Una sola voce rotta tra quelle elencate. D1 non pagata al capitolo 14. P2 = perduto non blocca (Il Debito non richiede le prove). |
| **Costo** | Quattro rinunce: la vendetta (Harcourt), il piano (Yanez), il ruolo (Sandokan), la lealtà a Brooke (Marianna). Nessun finale "vince". |

---

## 4. Ordine di valutazione al capitolo 16

Il capitolo 16 valuta i finali **in quest'ordine**. Il primo che ha tutte le condizioni necessarie è quello giocato. Il giocatore sceglie tra più finali solo dove indicato.

1. **Il Debito**, se tutte le sue condizioni sono vere. È l'unico finale che il giocatore non può scegliere: lo trova.
2. Se le prove sono divise, **scena di fusione**. Chi riceve decide.
3. **La Tigre** e **Il Capitano**, se entrambi possibili: il giocatore sceglie a chi consegnare. Se è possibile uno solo, si gioca quello.
4. **La Volpe**, se Sandokan accetta (o delega) e non è possibile nessuno dei precedenti.
5. **Finale di caduta** (proposto): se nessuno dei quattro è raggiungibile. Vedi sotto.

### Finale di caduta (da confermare)

Se il giocatore rifiuta Brooke senza prove sufficienti o senza unità, nessuno dei quattro finali si apre. Propongo un quinto esito, **La Cenere**: Hallam e la Compagnia attaccano Mompracem con Giro-Batol come guida, l'isola cade, Sandokan e Yanez fuggono (o uno solo), Harcourt non riesce a fermare niente e lascia l'orologio fermo. Non è un finale "buono" né un finale "cattivo": è la conseguenza di non aver costruito niente. È il finale che chi salta capitoli o rifiuta tutto trova. Se preferisci, lo sostituiamo con la Volpe come minimo garantito, ma perderemmo il peso del rifiuto.

---

## 5. Epiloghi per personaggio

| Personaggio | La Tigre | La Volpe | Il Capitano | Il Debito |
|-------------|----------|----------|-------------|-----------|
| **Marianna** | Segue Sandokan se ferita aperta, ma non restano insieme. Se rotta, parte. | Garante del patto. Sposa Sandokan solo se non rotta e D13 pagata; altrimenti garante e basta. | Parte con Harcourt a Londra, lascia una lettera a Sandokan. | Una promessa, non un lieto fine. |
| **Harcourt e l'orologio** | Non arresta Sandokan. Lo riavvia sull'ora esatta e lascia la Marina. | Orologio fermo per sempre, ha scelto la disciplina. | Lo riavvia nell'aula, mentre depone i registri. | Lo lascia al guardiano del faro di Labuan. |
| **Brooke** | Resta con la Compagnia senza credito: l'inchiesta lo sfiora. | Sovrano di una pace che ha comprato. | Imputato dell'inchiesta, perde Marianna. | Solo, sceglie se perdere tutto: l'unico che sceglie. |
| **Yanez** | Resta con Sandokan, in un'isola povera. | Decide al posto di Sandokan, e non viene perdonato del tutto. | Fugge o testimonia, secondo D1. | Rinuncia al suo piano. |
| **Kirana** | Resta se Bugis >= 2, altrimenti parte. | Parte con la sua gente, ha perso un'isola. | Collabora con Harcourt (D14). | Rimane testimone. |
| **Giro-Batol** | Dipende dalla sorte decisa nel capitolo 15. | Dipende dalla sorte. | Dipende. | Dipende. |
| **Rambai** | Resta fedele se Falchi >= 2. | Staccato (Falchi sotto 2). | Fuga o morte. | Resta se Falchi >= 2. |
| **Mompracem** | Libera, isolata, povera. | Porto protetto, senza anima. | Impoverita ma salva dalla guerra. | Un'isola che sceglie di restare. |

---

## 6. Percorsi tipici (controllo di raggiungibilità)

| Percorso | Cosa fa il giocatore | Finale |
|----------|----------------------|--------|
| **A. Il guerriero** | Rifiuta Brooke (C11 B), porta il registro del faro a Sandokan (C12 A), salva il libro (C13 F = B, furto), mantiene i Falchi. | La Tigre |
| **B. Il pacificatore** | Accetta l'offerta (C11 A), dà il registro a Brooke (C12 C), non va alla secca. | La Volpe |
| **C. Il testimone** | Dà il registro a Harcourt (C12 B), alleanza alla secca (C13 F = A), tiene Crane vivo. | Il Capitano |
| **D. Il confessore** | Dice la verità sul disegno, confessa nel capitolo 9 o 13, paga D13, D1, D4, salva D17 e D5. | Il Debito |
| **E. Il distratto** | Rifiuta Brooke, perde il libro, spreca il registro. | La Cenere |
| **F. Il doppio** | Accetta l'offerta, ma dà il registro a Harcourt. | Il Capitano o La Volpe: la scena di fusione decide. |

---

## 7. Cosa devono scrivere i capitoli 14, 15 e 16

**Capitolo 14 (La verità sulla rotta).** Deve:
- fissare **D1** (pagata prima, o no, secondo PAGE e C9) e **D4**;
- rivelare **Tomás** (morto in cella due mesi prima che Pell firmasse), **Whitlock** (ucciso dagli uomini di Pell) e **"A. P."** (l'acquisto dei 47 nel 1821, capitolo 7);
- valutare **PELL_FURIOUS** e dare a Pell una reazione verso Brooke e verso Harcourt;
- decidere se **Kitto** resta vivo;
- chiudere l'asse Yanez-Sandokan: **Sandokan verso Yanez** al termine decide l'eventuale delega alla Volpe e il Debito.

**Capitolo 15 (Il tradimento).** Deve:
- mostrare **Giro-Batol** che consegna la posizione di Mompracem, con la famiglia come ostaggio, e lasciare a Sandokan una scelta sul suo destino (perdonare, esiliare, giustiziare), che pesa su D15 e sugli Umori;
- applicare **RAMBAI_BREAKS_AWAY** se OFFER = accettata;
- stabilire se **Mompracem è esposta** (Famiglie e Falchi dopo la scelta su Giro-Batol), perché La Tigre dipende da loro;
- dare una scena a **Kirana** (D14, promessa) e a **Marianna** (riavvicinamento o chiusura).

**Capitolo 16 (La luna piena).** Deve:
- valutare la matrice nell'ordine della sezione 4;
- giocare la **scena di fusione** se le prove sono divise;
- giocare la **scena del Debito** solo se tutte le condizioni sono vere;
- offrire la scelta **Tigre / Capitano** solo se entrambi possibili;
- chiudere con gli epiloghi della sezione 5.

---

## 8. Decisioni prese e da confermare

**Prese (da te):**
- Interessi: convenzione attuale, con riduzioni protette.
- Ricordo di Giro-Batol nel capitolo 8: da tenere (tragedia, non sorpresa).
- Tomás: la riga del libro dice "non mantenere"; la morte la rivela Pell a voce, nel capitolo 14.
- Whitlock: morto, ucciso dagli uomini di Pell.
- "A. P." = Aldous Pell.
- D1 già pagata: niente doppia variante; nel capitolo 13 la riga si legge senza scelta.
- D16 e il patto: D16 resta pagata; se i Falchi vanno alla secca, Brooke -2 e la firma al capitolo 16 diventa condizionata.

**Da confermare:**
1. **La Cenere** come quinto esito, oppure la Volpe come minimo garantito.
2. **Soglia della prova** a 4 (modificabile): più bassa rende il gioco più indulgente, più alta lo rende più duro.
3. **Delega a Yanez** (La Volpe, OFFER sospesa): consentita solo con Sandokan verso Yanez >= 0 e D1 non rotta.
4. **Il Debito come finale "trovato"**: il giocatore non può sceglierlo. Se vuoi che possa tentarlo, serve una scelta esplicita al capitolo 16.
5. **Marianna a Londra** nel finale Il Capitano: dipende da C12_LOG = B o dalla scena di fusione. Se vuoi che sia sempre una sua scelta, serve una scena dedicata.

---

## 9. Aggiornamento dopo il capitolo 15

- **H1 può tornare a Marianna.** Se C12_LOG = C (Brooke) e Brooke restituisce il registro nel capitolo 15 (scena 4), H1 passa a Marianna e D10 torna aperta. In questo caso il registro del faro può essere dato, al capitolo 16, a chiunque: il giocatore (Marianna) decide, e tutti i finali tornano possibili (La Volpe solo se lo ridà a Brooke).
- **Giro-Batol e la trappola.** TRAP_ACTIVE riduce la forza di Hallam, ma non cambia le condizioni dei finali: dà solo più spazio a La Tigre (Mompracem tiene).
- **Kirana a Penang.** Se KIRANA_STATE = parte, i Bugis scendono di 2: La Tigre richiede Famiglie >= 2 e Falchi >= 2, non i Bugis, ma ne risente l'epilogo.
- **Rambai staccato.** Falchi -2: La Tigre richiede Falchi >= 2. Se sono già a 2 o meno, il finale è chiuso. In pratica La Tigre con OFFER = accettata è chiusa comunque, perché la matrice la esclude.
- **Marianna non avvisa (C15_MARIANNA = C).** Brooke verso Sandokan -2: La Volpe richiede Brooke verso Sandokan >= 1, quindi è chiusa. Resta aperta a chi ha altre strade.

---

## 10. Conteggio degli Umori e raggiungibilità (dopo il capitolo 15)

Ho enumerato tutte le combinazioni delle scelte che spostano gli Umori (capitoli 1, 5, 7, 10, 11 con rifiuto, 15) per verificare che La Tigre sia raggiungibile.

| Soglia di "Mompracem unita" | Combinazioni che la soddisfano (su 29.160) |
|-----------------------------|---------------------------------------------|
| Famiglie >= 2 e Falchi >= 2 (soglia originale) | 4,4 per cento |
| Famiglie >= 1 e Falchi >= 1 | 25,8 per cento |
| Famiglie >= 1, Falchi >= 1 e somma >= 3 (**soglia adottata**) | 19,9 per cento |
| Famiglie >= 1, Falchi >= 1 e somma >= 4 | 10,2 per cento |

**Perché la soglia originale non funzionava.** Quasi tutte le fonti spostano Famiglie e Falchi in direzioni opposte (chi sfama le famiglie delude i Falchi, e viceversa). Chiedere entrambe a 2 o più equivale a chiedere un equilibrio che le scelte tendono a rompere. La soglia adottata chiede due cose: nessuna delle due fazioni può essere ridotta a zero, e insieme devono mantenere una massa minima.

**Sei percorsi tipici, con la soglia adottata**

| Percorso | Famiglie | Falchi | Bugis | Flotta | Tigre (Umori) |
|----------|----------|--------|-------|--------|---------------|
| A. Il guerriero (riso alle famiglie, assalto, rifiuta, difesa) | 2 | 3 | 4 | 4 | sì |
| A'. Variante con riso in parti uguali | 1 | 3 | 4 | 4 | sì (somma 4) |
| A''. Talpa, ricevimento B, rifiuta | 3 | 0 | 4 | 3 | no (Falchi 0) |
| B. Il pacificatore (accetta) | 4 | 0 | 4 | 1 | non necessaria (Tigre esclusa) |
| C. Il testimone (tempo, trattare) | 3 | 0 | 4 | 2 | non necessaria |
| D. Il confessore (tempo, evacuare, Kirana va) | 4 | 0 | 2 | 2 | non necessaria |
| E. Il distratto (rifiuta, morte di Giro-Batol) | 0 | 4 | 0 | 4 | no (Famiglie 0) |

**Cosa ne ricavo.** Tigre richiede un percorso coerente (riso alle famiglie, assalto al convoglio, difesa del passaggio, perdono per Giro-Batol), ed è giusto: è il finale che chiede di aver costruito qualcosa. Gli altri tre finali non dipendono dagli Umori, quindi restano raggiungibili da qualunque percorso.
