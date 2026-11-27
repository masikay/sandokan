# VARIABILI DEL GIOCO (stato dopo il capitolo 16, testo completo)

Documento di servizio. Serve a scrivere i capitoli successivi senza contraddizioni e, più avanti, a modellare lo stato nel motore. Non è un testo da leggere in gioco.

Sigle: **P** = prologo. **C1-C16** = capitoli. **(nasc.)** = voce nascosta al giocatore. **Cond.** = condizione di una variante.

---

## 1. Tipi di variabile

| Tipo | Cos'è | Dove vive | Scala |
|------|-------|-----------|-------|
| **Flag** | Una scelta fatta dal giocatore, o un fatto che ne deriva. | Elenco della sezione 3. | Valore discreto (A/B/C, vero/falso) |
| **Debito (D)** | Una voce del Registro: debitore, creditore, tipo, peso, stato. | Sezione 4. | Peso 1-3. Stati: aperta, pagata, convertita, rotta. |
| **Rapporto** | Fiducia personale verso Sandokan o verso un altro protagonista. Non è un debito. | Sezione 5. | Da -2 a +3 |
| **Umore** | Fazioni di Mompracem: Famiglie, Falchi, Bugis, Flotta. | Sezione 6. | Da 0 a 4, partenza 2 (proposta) |
| **Risorse del cap. 6** | Credito, Rispetto, Marianna (usate solo da Brooke). | Sezione 7. | Locali al capitolo, con effetto residuo |

**Regola degli interessi.** A ogni fine di atto, ogni voce ancora aperta sale di 1 (max 3). **Eccezione (decisa):** una voce che nello stesso atto è stata ridotta (pagata in parte, scesa di peso) non riceve interessi alla fine di quell'atto. Gli atti finiscono dopo il capitolo 4, dopo l'11 e dopo il 16. I capitoli 5-10 citano **pesi di apertura** (prima degli interessi). La sezione 4 riporta il peso corretto con gli interessi dell'atto I, valido fino al capitolo 11. Gli interessi dell'atto II sono scattati **dopo** il capitolo 11, e la sezione 4 riporta anche il peso all'inizio del capitolo 12. Convenzione degli interessi dell'atto I da confermare (sezione 8, punto 1).

**Legame (capitolo 10).** È il Rapporto di Marianna verso Sandokan, calcolato **senza tetto** durante il capitolo 10 (somma di C3_MARIANNA, C7_ANSWER e degli effetti delle scene 2-5). Dopo il capitolo viene riportato al tetto +3. Soglie: 3 o più, complicità; 1-2, distanza; 0 o meno, partenza anticipata.

---

## 2. Cosa il capitolo 16 deve leggere (lista rapida)

Il capitolo 16 (La luna piena) valuta la **matrice dei finali** (`story/matrice_finali.md`). Qui l'elenco delle variabili che deve leggere, divise per finale. Tutte le sigle rimandano alle sezioni 3, 4, 5, 6 e 9.

**Per tutti i finali**
1. **OFFER** (C11_ANSWER: accettata / rifiutata / sospesa) e **MOON_ATTACK** (C14_PELL_OFFER, C15_PELL_ANSWER): previsto, sospeso o in attesa.
2. **HALLAM_FLEET:** sei navi, a un giorno. **TRAP_ACTIVE:** il passaggio che Hallam crede aperto è una secca.
3. **C15_COUNCIL** (difendere, evacuare, trattare) e gli **Umori** (Famiglie, Falchi, Bugis, Flotta).
4. **GIRO_BATOL_STATE** (alleato, spezzato, esiliato, prigioniero, morto) e **GIRO_FAMILY**.
5. **KIRANA_STATE** (resta / parte per Penang) e **D14**.
6. **RAMBAI_BREAKS_AWAY**.
7. **MARIANNA_ARRIVES** (di persona / biglietto in ritardo / non avvisa) e **RELATION_BROKEN**.
8. **TOMAS_LETTER** (in tasca a Sandokan).

**Per La Tigre e Il Capitano (le prove)**
9. **P1 e H1:** dove sta il registro del faro (Sandokan / Harcourt / Brooke / Marianna / Pell). Dopo il capitolo 15, H1 può tornare a Marianna se Brooke ha restituito il registro (C15 scena 4).
10. **P2 e H2 (LEDGER_A):** Harcourt (condiviso) / Sandokan / Pell (perduto o ceduto).
11. **PELL_ORDER**, **TESTIMONI** (Crane, Kitto vivo o morto, Marianna).
12. **Harcourt:** HARCOURT_BREAK_WITH_NAVY, giudizio di Hallam alla luna (Singapore), D3, D5 e Rapporto verso Sandokan.

**Per La Volpe**
13. **DELEGATE_TO_YANEZ** (Sandokan verso Yanez >= 0 e D1 non rotta), **Brooke verso Sandokan**, D16, D18.
14. **Credito e Rispetto di Brooke** (sezione 7), PELL_FURIOUS.

**Per Il Debito**
15. **D1, D3, D4, D5, D10, D12, D13** pagate o convertite (almeno cinque), nessuna tra **D1, D2, D3, D4, D5, D17** rotta. **D15** (pagata o rotta) e **D14** possono pesare nella scena.
16. **Rapporti:** Harcourt verso Sandokan >= 1, Sandokan verso Yanez >= 0, Brooke verso Sandokan >= 1, RELATION_BROKEN = ferita aperta.

**Per La Cenere (caduta)**
17. Nessuno dei precedenti raggiungibile.

---

## 3. Flag per capitolo

### Prologo

| Flag | Scelta | Valori | Effetto dichiarato | Riappare |
|------|--------|--------|--------------------|----------|
| **P1_BOARDING** | Come abbordare | A silenzio / B colpo d'avvertimento / C Yanez parla | Nessuno dichiarato oltre al tono. | Non usato (da decidere: vedi sezione 8). |
| **P2_PASSENGERS** | Dove mettere le passeggere | A cabina / B poppa con Yanez / C scialuppa | "Il bivio diventa irrilevante". | Non usato. |
| **P3_FINAL** | Ultimo bivio (tempo reale) | A cabina (mani bruciate) / B in acqua con gli uomini / C porta via Yanez | C1 si apre diversamente. **D2**: A Sandokan deve a Yanez, C Yanez deve a Sandokan, B nessuno. | C1, C9, D2. |

### Capitolo 1 (Mompracem)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C1_CRANE** | Destino di Abel Crane | A liberato / B trattenuto / C ucciso | A: **D6** aperta (Harcourt può incontrarlo, C8). B: D6 aperta e **D7** (Mak Tijah). C: D6 rotta, Mak Tijah -1. |
| **C1_KIRANA** | Risposta a Kirana ("Lo sapevi?") | A "No" / B "Lo so adesso" / C "Non è affar tuo" | Rapporto Kirana: A 0, B +1, C -1. |
| **C1_RICE** | Divisione delle riserve | A famiglie / B flotta / C bugis / D parti uguali | Umori (vedi sezione 6). **D7** si apre con B. Kirana +1 con C. |
| **C1_GIRO** | (sempre) La promessa a Giro-Batol | fisso | **D15** aperta. |

### Capitolo 2 (Singapore)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C2_WHITLOCK** | Come ottenere informazioni dal capo scrivano | A moneta / B domande di mestiere / C finto ispettore | A: scrivano dice che la riga fu corretta a mano. B: nome *Pell & Associati*. C: pagina intera, ma rischio di perdere la copertura. |
| **C2_CHESS** | Come giocare con Hale | A vincere / B perdere con eleganza / C giocare male | Fiducia di Hale (locale): A si chiude, B crepa, C parla di più. |
| **C2_PELL** | Reazione a Pell | A minacciarlo / B chiedere di Tomás / C dire che è finita | A: Pell più freddo. B: frase ambigua (ricomparirà). C: "ci sono cose che non si lasciano". |
| **C2_LEAD** | Cosa dice a Hale sulla Tigre | A "lo conosco di fama" / B pista falsa (Celebes/Sumatra) / C rifiuta di parlare | **Decide la variante di C4** (A/C: Pulau Nyiur, B: Kampung Batu Layar). B apre **D9**. |
| **C2_DRAWING** | Reazione al disegno di Anne | A "molto bello" / B "cosa farete?" / C "vi chiedo perdono" | C pesa di più: Hale lo legge come compassione. |
| **C2_SILENCE** | Come si giustifica il silenzio con sé stesso | A protezione / B calcolo / C paura | Movente di Yanez al capitolo 14. |

### Capitolo 3 (Il ballo di Labuan)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C3_SENTRY** | Come passare la sentinella | A ombra / B ospite smarrito / C Kirana distrae | B: la sentinella lo ricorda. C: Kirana -1 (si espone). Se scoperto: Marianna e Brooke arrivano prima in scena 4. |
| **C3_DOCUMENTS** | Cosa cerca nello studio | A solo il calendario / B documenti sparsi / C cofanetto | B: foglio *Halcyon* ("consegne varie, ordini diretti P."). C: vede il sigillo J.B. "Atti riservati. Inchiesta *Meridian*". Determina cosa sente. |
| **C3_CALENDAR** | (sempre, se prende il calendario) | vero | Abilita l'assalto del capitolo 5. |
| **C3_MARIANNA** | Risposta sul *Meridian* | A verità parziale / B bugia / C domanda | **D13** peso 1 / 2 / 1. Marianna +1 / 0 / 0. |
| **C3_BROOKE** | Risposta a Brooke ("Voi ve lo chiedete mai?") | A orgoglio / B onestà / C sfida | Brooke +1 / +2 / +1. B apre un dialogo al capitolo 11. |
| **C3_COIN** | (sempre) | vero | **D16** aperta. |

### Capitolo 4 (Il villaggio)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C4_VARIANT** | (derivata da C2_LEAD) | Pulau Nyiur / Batu Layar | Decide cosa brucia. |
| **C4_HALLAM** | Reazione agli ordini | A difende la fonte / B dubita / C tace | Atteggiamento di Hallam. |
| **C4_INTERROGATION** | Come interroga | A ispeziona / B chiede nomi a Pak Dollah / C parla a Ismail da solo | **ISMAIL_AS_EQUAL** = vero solo con C. Con A o B Ismail è "strumento". |
| **C4_CHOICE** | La decisione centrale | A obbedire / B rifiutare / C via di mezzo | Vedi sezione 4 (D8, D5, D9) e il capitolo 8 (nave: *Vigilant* con A o C, *Cormorant* con B). Giovani di Pulau Nyiur al cap. 10 solo con C. |

### Capitolo 5 (Segreti)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C5_COUNCIL** | Risposta al Consiglio | A assalto / B cercare la talpa / C rimandare | Umori (sezione 6). A: convoglio preso nel C7 (Pell lo saprà al cap. 11), Mak Tijah -1. B: Kirana +1. |
| **C5_Q1** | "Cosa hai fatto a Singapore?" | A solo il lavoro / B ammette un inglese ("Hale") / C "Singapore era chiusa" | A tiene. B si incrina: il nome **Hale** esce. C cede. |
| **C5_Q2** | "Chi sapeva?" | A indica Daeng Pawe / B divide la colpa / C battuta / D (solo Batu Layar) confessa il depistaggio | A apre **D17**. D rende nota **D9**. C cede sempre. |
| **C5_Q3** | "Mi hai mai mentito?" | A "No" / B "Non su Mompracem" / C "Chiedimelo domani" | A: **D1** +1. C: attiva la scadenza "Domani" (C9). |
| **C5_THREAD** | Cedimenti del Filo (derivata) | 0-1 / 2 / 3+ | Quanto Sandokan sospetta. Sempre: parte per Sulawesi e lascia l'isola a Yanez. |
| **C5_MESSAGE** | (sempre) Messaggio sigillato di Giro-Batol | vero | Seme del capitolo 15. |

### Capitolo 6 (La giornata del Rajah)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C6_HUME** | Lettera di Hume | A legge / B cestina / C risponde | A: Pell ne profitta. C: la scena 4 comincia più tardi. |
| **C6_VERDICT** | Menggi contro Moir | A condanna / B assolve e sequestra / C rinvia | A apre **D18**. Credito/Rispetto/Marianna (sezione 7). |
| **C6_CONCESSION** | Pell offre carbone in cambio del cofanetto | A firma e consegna / B firma, tiene / C rifiuta tutto / D firma con ispettore | **A: cofanetto consegnato, D10 rotta, finali 1 e 3 impossibili, scena 5 saltata.** D: Pell riporta la proposta (cap. 11). |
| **C6_LETTER** | Lettera di Marianna intercettata | A spedisce / B trattiene / C copia e spedisce / D ne parla a Marianna | A, C: la lettera arriva (C7). B: no. D: Marianna riscrive una versione breve. C: Brooke citerà la lettera al cap. 11. B: **D12** +1 a fine atto. |
| **C6_HAMID** | Il corriere | A impiccato / B commutato / C liberato | A: Kirana -2 al C7 (e verso Marianna). C: Kirana +1. |
| **C6_CONFESSION** | (solo se C6_LETTER = D) quanto dice a Marianna | A solo la lettera / B anche le altre / C tutto, anche Clara | **D12**: 2 / 2 (lei lo caccia) / 1. C: Marianna non si fida più dei suoi silenzi. |
| **C6_BOX_OPENED** | (solo se il cofanetto è rimasto) lo apre | sì / no | Sì: Brooke sa che la Compagnia c'era. No: resta ignorante, ma consapevole. |
| **C6_BOX_PLACED** | Dove lo lascia | A piedistallo (studio) / B cassaforte (camera) | Cambia **come** Marianna lo apre al C10. |

### Capitolo 7 (Il ricordo di Kirana)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C7_DAENG** | Risposta a Daeng Pawe | A verità (Yanez fece il nome) / B difende Yanez / C si scusa | Kirana +1 / -1 / +2. A: **D17** visibile a Sandokan. C: D17 peso -1. |
| **C7_REGISTER** | Reazione al registro di Tanjung Lanang | A nega / B accetta / C chiede chi comprava | Kirana -1 / +1 / +1. C: filo "**A. P.**" (non spiegato prima del cap. 14). |
| **C7_REPARATION** | Cosa offre a Kirana | A riconoscimento pubblico / B riparazione / C rimanda | A: **D14** pagata (Falchi -1). B: D14 convertita in promessa (scadenza cap. 16, Bugis +1). C: D14 aperta, Kirana -1. |
| **C7_SURVIVORS** | (solo se A) parole ai superstiti | A misurate / B personali / C dure | Tono; senza effetto numerico. |
| **C7_ANSWER** | Risposta alla lettera di Marianna | A solo la fame / B vuota / C domanda e un po' di verità / D tutto ("ero io") | A: Marianna +1. B: **D13** +1 a fine atto. C: Marianna +2, D13 -1. D: **D13 pagata**; il capitolo 12 cambia; Brooke leggerà. |

### Capitolo 8 (La cabina)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C8_CAPTURE** | Come reagisce alla *Vigilant* | A combatte / B si arrende per il *prau* / C si getta in mare | A: Daeng Pawe ferito, Kirana -1. B: Harcourt +1. C: Kirana -1. |
| **C8_GUILT** | Risposta a "Perché la bambina?" | A verità / B silenzio / C si prende la colpa | **D3**: A comincia a convertirsi. B resta. C sale di peso. |
| **C8_TANJUNG** | Risposta sul bombardamento | A "hai fatto fuoco lo stesso" / B "hai ragione a non dormire" / C "parliamo" | Harcourt +0 / -1 / +1 (Rapporti). |
| **C8_TOPIC** | Terzo argomento (la lampada) | A il padre / B Pulau Nyiur / C Hale (solo se C5_Q1 = B) | A: Harcourt sente "A. P." (indagine al cap. 13). C: Yanez (don Ruy) è collegato. |
| **C8_HALE** | (solo se C8_TOPIC = C) cosa dice | A nega / B "è un mio amico" / C "fatemi parlare con lui" | Harcourt 0 / +1 / 0. Rischio per Yanez al cap. 9. |
| **C8_SILENCE** | Perché tace sulla goletta | A non si fida / B protegge Yanez / C attende | Decide la reazione in cella (C9) e il tono con Yanez. |
| **C8_DESTINATION** | Cosa dice Harcourt (scena 4) | A Singapore / B Labuan / C indeciso | Cambia la rotta della *Vigilant* (C9). |
| **C8_D5** | Cosa dice Harcourt a Sandokan | A riconosce / B "ho eseguito un ordine" / C tace | **D5**: convertita (Sandokan +2) / aperta (0) / rotta (-2). **Decide l'esito del C9 scena 5.** |

### Capitolo 9 (La fuga)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C9_CELL** | Come reagisce Yanez | A recita il mercante / B domanda a Sandokan / C rifiuta l'identificazione | Quanto sospetta Harcourt. |
| **C9_KEY** | Come ottiene la chiave | A Reeve ubriaco / B furto / C Ismail (solo se ISMAIL_AS_EQUAL) | A: Reeve alla corte marziale, Harcourt -1. C: **D8** passa in parte a Yanez. |
| **C9_DIVERSION** | Diversivo | A incendio / B falsa vela / C lettera falsa di Hallam | A: il cuoco ustionato. B: Harcourt reagisce a un fantasma. C: Hallam sa della firma falsa. |
| **C9_BOAT** | Come lascia la nave | A *prau* di Kirana / B barca sola / C Karim (solo se C4_CHOICE = A o C) | A: Kirana +1, Daeng Pawe rischia per l'uomo che l'ha accusato. C: Karim paga se scoperto. |
| **C9_CHESS** | Tre mosse (toni) | Aggressivo / prudente / ingenuo, per mossa | Prudente alla prima mossa (variante Batu Layar): **D9** si segna. |
| **C9_CONFESSION** | Sul ponte, con la pistola | A scende e mente / B verità parziale / C confessione totale | B: **D4** pagata in parte. C: **D4** e **D1** pagate, il capitolo 14 cambia. |
| **C9_OUTCOME** | (derivata da C8_D5) | pistola abbassata / non spara, non ferma / spara | Spara: **Yanez ferito alla spalla**. Harcourt: Rapporto vedi sezione 5. |
| **C9_ANSWER** | "Come fai a saperlo?" | A mezza verità / B bugia / C "Chiedimelo a Mompracem" / D verità | A: D1 invariata. B: D1 +1. D: **D1 pagata**, D2 cambia. C: se C5_Q3 = C, Sandokan risponde "Domani è oggi". |
| **C9_COVER** | (sempre) | persa | Per Harcourt e per Hallam, "don Ruy" non esiste più. |


### Capitolo 10 (La tregua)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C10_OPENING** | Come apre il cofanetto (se esiste) | A cera sollevata / B sigillo rotto | B: Brooke se ne accorge al C11. |
| **C10_LOG** | Cosa fa del registro | A lo porta con sé / B ricopia la pagina / C lo rimette senza copiare | A: Brooke lo cerca, confronto al C11. B: nessuna conseguenza fino al C12. C: nessuna prova in mano. |
| **C10_RECEPTION** | Come riceve Marianna | A cerimonia / B da solo / C affidata a Kirana | Marianna +1 / +2 / 0. Falchi -1 con A e B. |
| **C10_HAMID** | (solo se Hamid impiccato) risposta di Marianna a Kirana | A perdono / B si difende / C tace | Kirana +1 / -1 / 0. Marianna -1 con A. *(Se Hamid è stato commutato Kirana lo dice senza risposta di Marianna; effetto come "liberato", Kirana 0.)* |
| **C10_DAENG** | (solo se C5_Q2 = A) cosa fa Sandokan | A ferma Rambai / B lascia sotto guardia / C non risponde | A: D17 salva, Falchi -1. B: Kirana -1. C: **D17 rotta**, Kirana -2, Bugis -1. |
| **C10_QUININE** | Accetta il chinino? | A sì / B metà / C rifiuta | D7: pagata / promessa (scad. C16) / rotta. |
| **C10_SILENCE** | Cosa fa mentre lei dipinge | A parla di sé / B parla di lei / C tace | Marianna +1 / +1 / +2. |
| **C10_D13** | Cosa dice sul *Meridian* (se D13 aperta) | A tutto / B una parte / C cambia discorso | D13 pagata (saldo +1) / -1 peso / +1 a fine atto. |
| **C10_REPORT** | Lettera a Brooke | A numeri veri / B ritoccati / C nessuno | A: offerta più dura al C11. C: Brooke capisce che Marianna ha cambiato posizione. |
| **C10_GIRO** | Cosa fa Marianna sul molo | A dice a Sandokan / B tace / C parla con Giro-Batol | Seme del C15. |
| **C10_BOND** | (derivata) | complicità (>=3) / distanza (1-2) / partenza anticipata (<=0) | Esito della scena 6. Complicità = bacio. Con partenza anticipata la scena 7 (l'alba, e il quasi-discorso di Yanez) viene saltata. |
| **C10_LOG_POSSESSION** | (derivata) | originale con Marianna / copia con Marianna / solo memoria / nessuno | Nessuno solo se C6_CONCESSION = A. Decide cosa ha in mano al C12. |
| **C10_YANEZ_KNOWS** | (derivata) | vero | Yanez ha capito che Marianna è la "signora" della promessa ad Anne (scena 3). Non lo dice. |
| **C10_CRANE_TALKED** | (derivata, solo se C1_CRANE = B) | vero | Marianna ha sentito Crane: sa che gli uomini di Mompracem tentarono di salvare Clara e Anne. |

### Capitolo 11 (L'offerta)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C11_LOG_CONFRONTATION** | (solo se Marianna ha portato via l'originale o rotto il sigillo) reazione di Brooke | A chiede indietro / B confessa di averlo letto / C tace | A: Marianna -1 verso Brooke. B: **D12 -1**, Marianna +1 verso Brooke. C: D12 +1 a fine atto (già a tetto 3: nessun effetto numerico, ma il silenzio resta). |
| **C11_LOG_CONFRONTATION_PELL** | (solo se C6_CONCESSION = A) | automatica | Marianna accusa Brooke di aver consegnato il registro. D12 nota a entrambi. Marianna -1 verso Brooke se non è già a quel livello. |
| **C11_CHIEFS** | Cosa chiede Brooke in cambio | A tre capi (Sherif di Marudu, Datu Tahir, Panglima Ladi) / B uno solo (lo Sherif) / C nessun capo, ma il disarmo delle tre fregate da corsa | Credito +2 / +1 / -2. Rispetto -1 / 0 / +2. Costo per Sandokan: amico (Panglima Ladi) con A e B; la flotta con C (Flotta -3, Falchi -3 totali). |
| **C11_ARMS** | Clausola sulle armi | A pubblicare i carichi / B ispettore / C nessuna | Credito -3 / 0 / +1. Rispetto +2 / 0 / 0. A: **D18 pagata** (se aperta), Marianna +2 verso Brooke. B: D18 -1. C: D18 rotta, Marianna -2 verso Brooke. |
| **C11_TRUTH** | (solo se C6_BOX_OPENED = sì) dire a Sandokan della goletta | A dirlo / B tacere | A: Credito -2, Brooke +2 agli occhi di Sandokan, Marianna +2. B: nessuno. |
| **C11_QUESTIONS** | Tre delle quattro domande di Sandokan | 1 "Perché adesso?" / 2 "Cosa succede a chi non firma?" / 3 "E gli altri capi?" (solo se A o B) / 4 "Voi cosa guadagnate?" | 2 con C10_REPORT = A: Marianna -1 verso Sandokan (ha riferito i numeri). |
| **C11_ANSWER** | Decisione sull'offerta | A accetta / B rifiuta / C chiede tempo (luna piena, 10 giorni) | Vedi sezioni 4, 5, 6. |
| **C11_PANGLIMA** | (solo se A e C11_CHIEFS = A o B) | tre giorni per andarsene | Concessione che Sandokan ottiene accettando. |
| **C11_KITTO** | Cosa fa Marianna sul faro | A cerca Harcourt / B torna a Mompracem / C non decide | Orientamento per il capitolo 12. A: D10 si inclina verso "pagata a Harcourt". |

### Capitolo 12 (Il disegno)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C12_DRAWING** | Cosa fa Yanez del disegno | A lo dice a Sandokan / B lo dà lui a Marianna / C lo tiene nascosto | A: Sandokan verso Yanez -1. B: Marianna verso Yanez -1 (ferita, ma onestà); Sandokan lo saprà più avanti, -1. C: Marianna verso Yanez -2, Sandokan verso Yanez -1. **D1** non si paga in nessun caso. |
| **C12_CONFESSES** | (solo se D13 è ancora aperta, scena 4b) Sandokan prima che lei legga il retro | A parla per primo / B tace | A: **D13 pagata**, Marianna verso Sandokan +1. B: D13 aperta fino alla sua domanda, Marianna verso Sandokan -1. |
| **C12_THOUGHT** | Cosa pensa Marianna in barca | A "prima guardo l'uomo, poi decido" / B "prima capisco se mi ha mentito" / C "non lo so ancora" | Solo tono della scena 6. |
| **C12_DISCOVERY** | (derivata da C12_DRAWING) come Marianna trova il disegno | 4a dalla mano di Yanez / 4b sul tavolo di Sandokan / 4c nel cappotto | Qualunque sia, legge il retro: la dedica ad Anne. |
| **C12_CONVERSATION** | Come parla a Sandokan (dopo il disegno) | A "non voglio più vedervi" / B "raccontatemi" / C "perché non me l'avete detto prima?" | A: **RELATION_BROKEN = rotta**, Marianna verso Sandokan -3 (tetto -2). B: ferita aperta. C: ferita aperta se la risposta è onesta, altrimenti rotta. |
| **C12_ACCOUNT** | (derivata da P3_FINAL) cosa Sandokan racconta della notte | A corse alla cabina / B si gettò in acqua / C trascinò via Yanez | A: Marianna piange (mani bruciate). B: verità senza consolazione. C: guarda Yanez. Se CRANE_TALKED, Marianna chiede di Crane. |
| **C12_LOG** | A chi dà il registro del faro | A Sandokan / B Harcourt (via Kirana) / C Brooke / D a nessuno | **D10**: pagata a Sandokan / pagata a Harcourt / rotta / resta aperta. Rapporti: A Sandokan verso Marianna +1; B Sandokan verso Marianna -1; C Brooke verso Marianna +1, Sandokan verso Marianna -1; D tutti 0. |
| **C12_YANEZ_ANNE** | (sempre, scena finale) | vero | Yanez dice a Marianna "Ho ucciso Anne". Lei: "Non vi perdono." |

### Capitolo 13 (Il relitto)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C13_APPROACH** | Come va alla secca | A un *prau* con sei uomini / B tre barche con Rambai e i Falchi / C Sandokan e Yanez soli | B: Falchi +1, Kirana -1, **la scena 6 diventa combattimento aperto e il libro è perduto (esito C forzato)**. Se OFFER = accettata, il patto con Brooke è in pericolo (vedi sezione 8). C: nessun appoggio. |
| **C13_YANEZ_WARNING** | Cosa dice Yanez a Sandokan sul prau | A "nel libro potrebbe esserci il mio nome" / B niente / C mente ("non c'è niente") | A: D1 -1 (ridotta), Sandokan verso Yanez +1. C: D1 +1, Sandokan verso Yanez -1 (quando scopre). Se D1 già pagata: scelta diversa (sezione 8). |
| **C13_ARRIVAL** | Come si avvicina | A *Vigilant* con bandiera bianca / B *Halcyon* di nascosto / C aspetta l'alba | B: **PELL_ORDER** (firmato "A. Pell": affondare la *Vigilant* e dire che è stata attaccata dai pirati). C: la *Halcyon* arriva per prima. |
| **C13_HARCOURT** | Cosa propone a Harcourt | A alleanza / B chiedere la cassetta / C minacciare | A: Harcourt accetta se il suo Rapporto verso Sandokan è >= 1. B: Harcourt verso Sandokan -1, Harcourt armato in scena 5. C: con PELL_ORDER convince (0), senza è una minaccia vuota (-1). |
| **C13_PAGE** | Cosa fa Yanez della riga "Rotta ottenuta da R. de A., macaense. Compenso: promettere T. de G. Non mantenere." | A la legge ad alta voce / B la salta / C la strappa | A: **D1 e D4 pagate**, Sandokan verso Yanez saldo 0. B: D1 +1, Harcourt sospetta. C: **D1 rotta se scoperta**, il libro perde la pagina del carico "a perdere" (la prova più forte contro Pell). |
| **C13_CLASH** | Come si chiude lo scontro | A combatte con Harcourt (alleanza) / B prende il libro e fugge (furto) / C getta il libro in mare (perdita) | **LEDGER_A**: Harcourt (condiviso) / Sandokan / perduto. A: Harcourt verso Sandokan +2, rottura con la Marina. B: Harcourt -1. C: Harcourt -2. |

### Capitolo 14 (La verità sulla rotta)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C14_TELLS** | Cosa fa Yanez della lettera e della nota di Tomás (prima dell'incontro con Pell) | A lo dice subito a Sandokan / B tace fino all'incontro / C brucia la nota e tiene la lettera | A: **D1 pagata** (se aperta), Sandokan verso Yanez +1. C: Sandokan verso Yanez -1 (quando scopre). |
| **C14_TRUTH** | Il Conto sulla rotta, davanti a Pell e Sandokan (solo se D1 non è già pagata) | A la dice per primo / B lascia che Pell parli / C nega | A: **D1 pagata**, **D4 pagata** (se aperta), Sandokan verso Yanez saldo 0. B: **D1 rotta**, Sandokan verso Yanez -2, delega alla Volpe chiusa. C: D1 aperta (+1 se Sandokan ha la riga del libro). |
| **C14_TOMAS** | Come reagisce a "Vostro fratello morì il nove luglio" | A rabbia / B freddezza ("dov'è sepolto?") / C silenzio | A: Sandokan verso Yanez +1. B: nessun effetto. C: Sandokan verso Yanez +1, ma **Yanez perde la voce** per il resto della scena (non può scegliere C14_AP). |
| **C14_AP** | Cosa fa Yanez davanti a "A. P." (solo se non ha perso la voce) | A difende Sandokan / B tace / C usa l'informazione contro Pell | A: Sandokan verso Yanez +1. C: una seconda arma contro Pell (un registro di schiavi). |
| **C14_PELL_OFFER** | Risposta alla proposta di Pell (richiamo degli ordini di Hallam, salma di Tomás, dimissioni, in cambio delle prove) | A accetta / B rifiuta / C temporeggia | A: **LEDGER_A = Pell** (se hanno il libro), La Tigre e Il Capitano chiusi, MOON_ATTACK sospeso. B: **MOON_ATTACK previsto**. C: in attesa, scadenza al capitolo 15. |
| **C14_MOTIVE** | Cosa dice Yanez a Sandokan sul silenzio (voce da C2_SILENCE) | A "no" (non ha pensato a lui) / B "sì, e che mi avresti perdonato" / C "ho fatto un conto, era sbagliato" | A: Sandokan verso Yanez 0. B: +1. C: +1, **D1 -1**. |
| **C14_FORGIVENESS** | (derivata) risposta di Sandokan | perdona e offre il posto (delega possibile) / perdona ma non offre il posto (D1 rotta) | Se D1 rotta (C14_TRUTH = B): "Non ti darò il mio posto". Altrimenti: "Ti darò, se serve, il mio posto." |

### Capitolo 15 (Il tradimento)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C15_PELL_ANSWER** | (solo se C14_PELL_OFFER = C) risposta a Pell entro mezzogiorno | A accetta / B rifiuta | A: **LEDGER_A = Pell**, La Tigre e Il Capitano chiusi (ma l'attacco è già in mare: Hallam non ha ricevuto il richiamo). B: MOON_ATTACK previsto. |
| **C15_GIRO** | Cosa fa di Giro-Batol | A perdona e prova a salvare la famiglia / B giudica / C lo usa (doppio gioco) | A: Daeng Pawe parte; **D15 pagata** se la famiglia è salva. B: vedi C15_PENALTY. C: secondo messaggio con passaggio e notte falsi; riesce solo se la famiglia è salva (TRAP_ACTIVE). |
| **C15_PENALTY** | (solo se C15_GIRO = B) | esilio / prigione / morte | Esilio: Falchi -1, D15 aperta. Prigione: Falchi +1, D15 rotta. Morte: Falchi +2, Famiglie -2, Kirana -1, D15 rotta per sempre. |
| **C15_RESCUE** | (derivata, solo se C15_GIRO = A o C) GIRO_FAMILY | salva / persa | **Salva** se Daeng Pawe è libero (D17 non rotta) **e** Kirana verso Sandokan >= 0. **Persa** altrimenti: la Compagnia ha già portato la famiglia a Singapore. |
| **C15_KIRANA** | Cosa dice a Kirana sulla lettera di Pell (Daeng Hawa, i sette vivi, i bugis fuori dalla battaglia) | A "va'" / B "resta" / C "andremo insieme, dopo" | A: **D14 pagata**, Bugis -2, Kirana verso Sandokan +2, KIRANA_STATE = parte per Penang. B: Kirana verso Sandokan -1, D14 aperta, resta. C: D14 in promessa (scadenza C16), Bugis +1, Kirana 0, resta. |
| **C15_MARIANNA** | Cosa fa Marianna davanti all'avviso di Brooke | A va di persona / B manda un corriere / C non manda | A: MARIANNA_ARRIVES = di persona, Marianna verso Brooke +1. B: biglietto in ritardo, 0. C: non avvisa, Marianna verso Brooke -1, **Brooke verso Sandokan -2**. |
| **C15_LOG_RETURNED** | (derivata, solo se C12_LOG = C) Brooke restituisce il registro a Marianna | sì / no | Sì: **H1 = Marianna**, **D12 pagata**, Brooke verso Sandokan +1, Marianna verso Brooke +2. D10 da rotta torna a aperta (vedi sezione 8). |
| **C15_COUNCIL** | Difesa di Mompracem | A difendere il passaggio / B evacuare i civili / C trattare con Hallam | A: Falchi +1, Famiglie -1 (base di La Tigre). B: Famiglie +1, Falchi -1 (base di Il Debito e La Volpe). C: Falchi -1, Bugis +1 (rischiosa). |

### Capitolo 16 (La luna piena)

| Flag | Scelta | Valori | Effetto dichiarato |
|------|--------|--------|--------------------|
| **C16_LOG** | (solo se H1 = Marianna) a chi dà il registro del faro nella scena 1B | A Sandokan / B Harcourt / C Brooke / D a nessuno | A: H1 = Sandokan, D10 pagata. B: H1 = Harcourt, D10 pagata. C: H1 = Brooke, D10 rotta. D: resta aperta, decide nella scena 3. |
| **C16_MERGE** | (solo se H1 e H2 in mani diverse e fiducia reciproca) cosa fa Sandokan | A consegna la sua metà a Harcourt / B prende la metà di Harcourt / C nessuno le prende | A: Il Capitano, D3 convertita. B: La Tigre, D5 rotta, Harcourt verso Sandokan -3. C: si procede a La Volpe o La Cenere. |
| **C16_TERMS** | (solo La Volpe) termini del patto | A testo del capitolo 11 / B seggio nel consiglio di Sarawak / C i capi restano fuori | B: Credito di Brooke -1, Sandokan meno prigioniero. C: Panglima Ladi salvo, Brooke perde il consenso della Compagnia. |
| **ENDING** | (derivata dalla matrice) | La Tigre / La Volpe / Il Capitano / Il Debito / La Cenere | Valutato in ordine: Debito, fusione, Tigre o Capitano (scelta se entrambi), Volpe, Cenere. |

---

## 4. Registro dei Debiti: stato per voce

"Peso inizio C11" = peso di apertura, più gli interessi dell'atto I (se la voce era già aperta in C1-C4). "Peso inizio C12" = dopo gli interessi dell'atto II (quasi tutto a tetto 3). "Fisso" = non cambia con gli interessi.

| ID | Debitore → creditore | Tipo | Peso inizio C11 | Modificatori (fino al C15) | Stato alla fine del C15 | Peso inizio C12 |
|----|----------------------|------|-----------------|----------------------------|-------------------------|-----------------|
| D1 | Yanez → Sandokan | Verità (rotta) | **2** | C5_Q3=A +1; C9_ANSWER=B +1; C9_ANSWER=D o C9_CONFESSION=C: pagata. C12_DRAWING: nessuna variazione numerica (resta aperta anche con A o B). **C13_YANEZ_WARNING: A -1 (ridotta), C +1. C13_PAGE: A pagata, B +1, C rotta se scoperta. C14_TELLS=A o C14_TRUTH=A: pagata. C14_TRUTH=B: rotta. C14_TRUTH=C: +1 se Sandokan ha la riga. C14_MOTIVE=C: -1** | Aperta o pagata | **3** (se aperta) |
| D2 | Sandokan ↔ Yanez | Vita | **2** | P3=C: pagata al C9. P3=A: +1 al C9. P3=B: si apre al C9 (peso 1) | Dipende da P3 | **3** (P3=A), **2** (P3=B), pagata (P3=C) |
| D3 | Sandokan → Harcourt | Colpa (Clara, Anne) | **3** fisso | C8_GUILT=A: in conversione. **C13_CLASH=A (alleanza): converte in parte (-1)**; B resta; C si aggrava | Aperta o in conversione | **3** |
| D4 | Yanez → Harcourt | Verità (Compagnia) | **3** | C9_CONFESSION=B: pagata in parte (-1). =C: pagata. **C13_PAGE=A: pagata (se ancora aperta). C14_TRUTH=A: pagata (se aperta)** | Aperta, parziale o pagata | **3** se aperta intera; **2** se pagata in parte (ridotta nell'atto: niente interessi) |
| D5 | Harcourt → Sandokan | Colpa (Tanjung Lanang) | **3** fisso | C8_D5: A convertita, B aperta, C rotta. **C13_CLASH=A: se aperta, si converte; B o C: resta o si rompe** | Convertita / aperta / rotta | **3** (se aperta) |
| D6 | Sandokan → Abel Crane | Verità | **2** (se aperta) | C1_CRANE=A: pagata al C8. =B: Crane a Mompracem. =C: rotta | Pagata / aperta / rotta | **3** (se aperta) |
| D7 | Sandokan → Mak Tijah | Fiducia | **2** (se aperta) | C10_QUININE: A pagata, B promessa (scad. C16), C rotta | Pagata / promessa / rotta | **3** (promessa) |
| D8 | Harcourt → Pulau Nyiur | Colpa | **3** (A) / **2** (C) | C4_CHOICE=B: nessuna. C9_KEY=C: parte a Yanez | Aperta (se A o C) | **3** |
| D9 | Yanez → Kampung Batu Layar | Colpa | **3** | C5_Q2=D: nota a Sandokan. C9_CHESS=prudente: si segna | Aperta (solo C2_LEAD=B) | **3** |
| D10 | Marianna → Clara | Promessa (registro del faro) | **3** | C6_CONCESSION=A: rotta. C11_KITTO=A: si inclina verso Harcourt. **C12_LOG**: A pagata a Sandokan, B pagata a Harcourt, C rotta (Brooke), D resta aperta. **C13: se pagata, completata dal LEDGER_A (due prove nelle mani di chi le ha)** | Pagata (a Sandokan o a Harcourt) / rotta / aperta fino al C16 | **3** (se aperta) |
| D11 | Marianna → Brooke | Vita | **3** fisso | Nessuno | Aperta | **3** |
| D12 | Brooke → Marianna | Verità (lettere, registro, armi) | **3** | C6_LETTER=B +1 (solo se non ridotta). C6_CONFESSION: A 2, B 2, C 1. C11_LOG_CONFRONTATION: B -1, C +1 (a tetto). **C12_LOG=C (a Brooke): convertita in parte in fiducia (-1)**. **C15_LOG_RETURNED=sì: pagata** | Aperta, nota a Marianna | **3** se mai ridotta; altrimenti il valore ridotto (1-2, meno 1 con C11 B) senza interessi |
| D13 | Sandokan → Marianna | Verità (*Meridian*) | **2** / **3** | C7_ANSWER=D o C10_D13=A: pagata. C7_ANSWER=C -1 e C10_D13=B -1 (ridotta). C10_D13=C +1 a fine atto (solo se non ridotta). **C12_CONVERSATION** (se ancora aperta): B o C onesta = pagata, A o C evasiva = rotta | Pagata / rotta / aperta | **3** se mai ridotta; altrimenti il valore ridotto (1-2) senza interessi |
| D14 | Sandokan → Kirana e il suo popolo | Colpa ereditata | **2** | C7_REPARATION: A pagata, B promessa, C aperta. **C15_KIRANA: A pagata, B aperta (peso 3), C promessa (scad. C16)** | Pagata / promessa / aperta | **3** (promessa o aperta) |
| D15 | Sandokan → Giro-Batol | Promessa | **3** | **C15_GIRO**: A o C con famiglia salva = pagata; A o C con famiglia persa = rotta; B: esilio aperta, prigione e morte rotta | Pagata / aperta / rotta | **3** |
| D16 | Sandokan → Brooke | Vita (moneta) | **2** | **C11_ANSWER=A: pagata.** =B o C: aperta | Pagata / aperta | **3** (se aperta) |
| D17 | Yanez → Daeng Pawe e Kirana | Colpa (accusa falsa) | **2** | C7_DAENG=C -1 (ridotta). C10_DAENG: A salvata, B aperta, C rotta. **C15: se Daeng Pawe parte per il riscatto e riesce, si può dichiarare pagata (costo emotivo ripagato)** | Aperta / rotta (solo se C5_Q2=A) | **3** se mai ridotta; **1** se C7_DAENG=C (niente interessi) |
| D18 | Brooke → Tuai Menggi | Colpa (condanna) | **2** | **C11_ARMS**: A pagata, B -1 (ridotta), C rotta | Pagata / aperta / rotta (solo se C6_VERDICT=A) | **3** se mai ridotta; **1** con C11_ARMS=B (niente interessi) |

**Regola di lettura.** D7, D17 e D18 esistono solo se la condizione lo permette.

---

## 5. Rapporti (fiducia personale)

Scala -2 a +3. Partenza 0 per tutti (proposta). Le somme sono cumulative.

### Kirana → Sandokan
| Fonte | Valore |
|-------|--------|
| C1_KIRANA | A 0 (dubbio), B +1, C -1 |
| C1_RICE = C | +1 |
| C3_SENTRY = C | -1 |
| C5_COUNCIL = B | +1 |
| C5_Q2 = A (Daeng indicato) | -1 al C7, quando lo scopre (da Daeng) |
| C6_HAMID | A impiccato -2 (anche verso Marianna), C liberato +1 |
| C7_DAENG | A +1, B -1, C +2 |
| C7_REGISTER | A -1, B +1, C +1 |
| C7_REPARATION | C -1 (A e B non cambiano il Rapporto: cambiano D14) |
| C8_CAPTURE | A -1, C -1, B 0 |
| C9_BOAT = A | +1 |
| C11_ANSWER = A con capi bugis consegnati (C11_CHIEFS = A o B) | -2 |
| C10_RECEPTION = C | 0 (e Bugis +1) |
| C10_HAMID (solo Hamid impiccato) | A +1, B -1, C 0 |
| C10_DAENG (solo se Daeng accusato) | B -1, C -2 (A: 0) |

### Marianna → Sandokan
| Fonte | Valore |
|-------|--------|
| C3_MARIANNA | A +1, B 0, C 0 |
| C6 (giorno del Rajah) | Se Brooke condanna Menggi: lei -1 verso Brooke (non verso Sandokan) |
| C7_ANSWER | A +1, B 0, C +2, D rischioso (decide al C12) |
| C10_RECEPTION | A +1, B +2, C 0 |
| C10_HAMID = A (perdono) | -1 (si sente colpevole) |
| C10_QUININE | A +1, B 0, C -1 |
| C10_SILENCE | A +1, B +1, C +2 |
| C10_D13 | A saldo +1 (-2 sul momento, +3 per la verità detta da lui), B -1, C 0 (D13 sale a fine atto) |
| C10_REPORT (lettera a Brooke) | A -1 (più tardi, quando lo scopre), B 0, C +1 |
| C12_CONFESSES | A +1, B -1 |
| C10_GIRO | A +1, B 0, C 0 |
| **Legame** | somma senza tetto di tutte le righe sopra più C3 e C7; poi tetto +3 |
| C11_ANSWER | A +1 se i capi consegnati non esistono (C11_CHIEFS = C), -1 se sì; B +1; C 0 |
| C12_CONVERSATION | A -3 (tetto -2, **rotta**); B saldo 0; C saldo 0 se onesta, altrimenti -3 |
| C12_LOG | A +1 (a Sandokan), B -1 (a Harcourt), C -1 (a Brooke), D 0 |
| C11_QUESTIONS (domanda 2 con C10_REPORT = A) | -1 (lo vede riferire i numeri) |

### Kirana → Sandokan (aggiunta C15)
| Fonte | Valore |
|-------|--------|
| C15_KIRANA | A +2, B -1, C 0 |
| C15_PENALTY = morte | -1 |

### Marianna → Brooke (nuova)
| Fonte | Valore |
|-------|--------|
| C6 giudizio | A -1, B +1, C 0 |
| C6 concessione | A -2 (quando lo scopre al C10) |
| C6 ragazzo (Hamid) | impiccato -2, commutato +1, liberato +2 |
| C6 confessione | A freddo, B lei lo caccia, C "non vi perdono" (smette di fidarsi dei suoi silenzi) |
| C10 scena 1: cera rifusa (C6_BOX_OPENED = sì) | -1 (capisce che Brooke ha letto e taciuto) |
| C10 scena 1: piedistallo vuoto (C6_CONCESSION = A) | -2 (già in tabella: qui lo scopre) |
| C11 scena 1: confronto sul registro | A chiede indietro -1, B confessa +1, C tace 0 |
| C11_ARMS | A +2, B 0, C -2 |
| C11_TRUTH = A | +2 |
| C11 consegna dei capi (se accetta Sandokan) | nessun effetto diretto; Marianna verso Sandokan cambia (vedi sopra) |
| C12_LOG = C (a Brooke) | +1 |
| C15_MARIANNA | A +1, B 0, C -1 |
| C15_LOG_RETURNED = sì | +2 |

### Marianna → Yanez (nuova)
| Fonte | Valore |
|-------|--------|
| C12_DRAWING = B (lo dà lui) | -1 (ferita, onestà) |
| C12_DRAWING = C (nascosto) | -2 |
| C12_YANEZ_ANNE | "Non vi perdono." Nessun effetto numerico: segna che ha sentito. |

### Sandokan → Yanez (nuova)
| Fonte | Valore |
|-------|--------|
| C9_ANSWER | A 0, B -1, C 0, D +1 (a un costo) |
| C12_DRAWING = A o C | -1 (da stanotte, o quando lo scopre) |
| C12_DRAWING = B | -1 (quando lo scopre, più avanti) |
| C13_YANEZ_WARNING | A +1, B 0, C -1 (quando scopre) |
| C13_PAGE | A saldo 0 (-2 sul momento, +2 per l'onestà), B -1, C -1 (se scoperto) |
| C14_TELLS | A +1, B 0, C -1 (quando scopre) |
| C14_TRUTH | A saldo 0 (-2, +2), B -2, C -1 se scoperto |
| C14_TOMAS | A +1, B 0, C +1 |
| C14_AP | A +1, B 0, C 0 |
| C14_MOTIVE | A 0, B +1, C +1 |
| C14_PELL_OFFER = A | -1 se è Yanez a dire sì, 0 se è Sandokan |

### Brooke → Sandokan
| Fonte | Valore |
|-------|--------|
| C15_MARIANNA = C (non avvisa) | -2 (ha mancato la sua parola) |
| C15_LOG_RETURNED = sì | +1 |
| C3_BROOKE | A +1, B +2, C +1 |
| C11_TRUTH = A (dice della goletta) | +2 (agli occhi di Sandokan: un nemico che non mente) |
| C11_ANSWER | A accetta +2, B rifiuta +1, C tempo 0 |
| C3 moneta | **D16** aperta (non è un Rapporto) |

### Harcourt → Marianna (nuova)
| Fonte | Valore |
|-------|--------|
| C12_LOG = B (lettera) | 0 (non si conoscono; il disegno è con lei) |

### Harcourt → Sandokan
| Fonte | Valore |
|-------|--------|
| C8_CAPTURE = B | +1 |
| C8_TANJUNG | A 0, B -1, C +1 |
| C8_HALE | A 0, B +1, C 0 |
| C9_KEY = A (Reeve ubriaco) | -1 |
| C9_CONFESSION (verso Yanez) | B 0 (sospende), C -1 (ha tradito il capitano) ma +2 a lungo termine |
| C13_HARCOURT | A +1 (se già >= 1), B -1, C 0 con PELL_ORDER / -1 senza |
| C13_CLASH | A +2, B -1, C -2 |

### Sandokan → Harcourt
| Fonte | Valore |
|-------|--------|
| C8_D5 | A +2, B 0, C -2 |

### Kirana (aggiunta C13)
| Fonte | Valore |
|-------|--------|
| C13_APPROACH = B | -1 (le sue barche in mezzo a una battaglia) |

### Mak Tijah
| Fonte | Valore |
|-------|--------|
| C1_CRANE = C (ucciso) | -1 |
| C1_RICE = B (flotta) | smette di parlargli (cap. 10) |
| C5_COUNCIL = A (assalto) | -1 |
| C10_QUININE | A +1, B 0, C -2 |

### Hallam
| Fonte | Valore |
|-------|--------|
| C4_CHOICE = B | +2 (la nave minore è un favore) |

### Ismail
| Fonte | Valore |
|-------|--------|
| C4_INTERROGATION = C | ISMAIL_AS_EQUAL (alleato possibile al C9, C13, C16) |

### Altri personaggi (senza Rapporti numerici)
- **Daeng Pawe:** legato a **D17**. Stato dopo il C10: libero (A), legato e sorvegliato (B), picchiato da Rambai (C).
- **Rambai:** se Sandokan lo ha fermato (C10_DAENG = A) ha un rancore (**RAMBAI_GRUDGE**), che torna al capitolo 15.
- **Reeve:** legato a **C9_KEY** (corte marziale se ubriacato).
- **Yanez:** copertura persa, ferito se C9_OUTCOME = spara, e sa che Marianna è la "signora" di Anne (C10_YANEZ_KNOWS).
- **Giro-Batol:** il pacchetto della notte è stato visto da Marianna (C10_GIRO) e il ricordo del capitolo 8 lo indica come tramite.

---

## 6. Umori di Mompracem

Partenza 2 per ogni fazione (proposta). Valori numerici del C1 ricostruiti dalla tabella degli effetti, da confermare.

| Fonte | Famiglie | Falchi | Bugis | Flotta |
|-------|----------|--------|-------|--------|
| C1_RICE = A (famiglie) | +1 | -1 | 0 | 0 |
| C1_RICE = B (flotta) | -1 | +1 | 0 | +1 |
| C1_RICE = C (bugis) | 0 | -1 | +1 | 0 |
| C1_RICE = D (uguali) | 0 | 0 | 0 | 0 |
| C5_COUNCIL = A (assalto) | 0 | +1 | -1 | +1 |
| C5_COUNCIL = B (talpa) | +1 | -1 | +1 | 0 |
| C5_COUNCIL = C (rimandare) | 0 | -1 | 0 | 0 |
| C7_REPARATION = A (pubblico) | 0 | -1 | +1 | 0 |
| C7_REPARATION = B (riparazione) | 0 | 0 | +1 | 0 |
| C7_REPARATION = C (rimandare) | 0 | 0 | -1 | 0 |
| C10_RECEPTION = A (cerimonia) | +1 | -1 | 0 | 0 |
| C10_RECEPTION = B (da solo) | 0 | -1 | 0 | 0 |
| C10_RECEPTION = C (a Kirana) | 0 | 0 | +1 | 0 |
| C10_DAENG = A (ferma Rambai) | 0 | -1 | 0 | 0 |
| C10_DAENG = C (non risponde) | 0 | 0 | -1 | 0 |
| C10_QUININE = A (accetta) | 0 | -1 se lo sanno | 0 | 0 |
| C10_QUININE = C (rifiuta) | -1 | 0 | 0 | 0 |
| C11_ANSWER = A (accetta) | +1 | -2 | -1 | -1 |
| C11_ANSWER = B (rifiuta) | -1 | +1 | +1 se i capi erano bugis | +1 |
| C11_ANSWER = C (tempo) | 0 | -1 | 0 | 0 |
| C11_ANSWER = A (accetta) con C11_CHIEFS = C (disarmo delle fregate) | 0 | -1 in più | 0 | -2 in più (totale: Falchi -3, Flotta -3) |
| C13_APPROACH = B (Falchi alla secca) | 0 | +1 | 0 | 0 |
| C15_GIRO = A (perdona, salva) | +1 | -1 | 0 | 0 |
| C15_PENALTY = esilio | 0 | -1 | 0 | 0 |
| C15_PENALTY = prigione | 0 | +1 | 0 | 0 |
| C15_PENALTY = morte | -2 | +2 | 0 | 0 |
| C15_KIRANA = A (lascia andare) | 0 | 0 | -2 | 0 |
| C15_KIRANA = C (promessa) | 0 | 0 | +1 | 0 |
| C15_COUNCIL = A (difesa) | -1 | +1 | 0 | 0 |
| C15_COUNCIL = B (evacuare) | +1 | -1 | 0 | 0 |
| C15_COUNCIL = C (trattare) | 0 | -1 | +1 | 0 |
| RAMBAI_BREAKS_AWAY | 0 | -2 | 0 | 0 |

**Soglie usate dai finali (riviste dopo il conteggio):** La Tigre richiede Famiglie >= 1, Falchi >= 1 e Famiglie + Falchi >= 3 al capitolo 16. La soglia originale (entrambe a 2 o più) era raggiungibile solo nel 4,4 per cento delle combinazioni. Vedi `matrice_finali.md`, sezione 10.

---

## 7. Risorse locali del capitolo 6

Servono solo dentro il capitolo, ma lasciano un residuo. Brooke non le rivede fino al capitolo 11.

| Scelta | Credito | Rispetto | Marianna |
|--------|---------|----------|----------|
| C6_VERDICT = A | +1 | -2 | -1 |
| C6_VERDICT = B | -2 | +2 | +1 |
| C6_VERDICT = C | -1 | -1 | 0 |
| C6_CONCESSION = A | +3 | -1 | -2 |
| C6_CONCESSION = B | +2 | 0 | 0 |
| C6_CONCESSION = C | -3 | +2 | +1 |
| C6_CONCESSION = D | 0 | +1 | 0 |
| C6_HAMID impiccato | +1 | -1 | -2 |
| C6_HAMID commutato | -1 | +1 | +1 |
| C6_HAMID liberato | 0 | +1 | +2 |

**Residuo da usare al capitolo 11:** il Credito alto indica una Compagnia compiacente (Brooke ha margine). Il Credito basso indica che Brooke ha bisogno di un'intesa con Sandokan. Il Rispetto alto rende credibile l'offerta ai capi pirati.

### Residui del capitolo 11 (Credito e Rispetto di Brooke)

| Scelta | Credito | Rispetto | Marianna → Brooke |
|--------|---------|----------|-------------------|
| C11_CHIEFS = A (tre capi) | +2 | -1 | 0 |
| C11_CHIEFS = B (uno) | +1 | 0 | 0 |
| C11_CHIEFS = C (nessuno) | -2 | +2 | 0 |
| C11_ARMS = A (pubblica) | -3 | +2 | +2 |
| C11_ARMS = B (ispettore) | 0 | 0 | 0 |
| C11_ARMS = C (nessuna) | +1 | 0 | -2 |
| C11_TRUTH = A (dice la goletta) | -2 | 0 | +2 |

**Uso:** un Credito molto basso (somma negativa) scatena la reazione di Pell nel capitolo 14 (**PELL_FURIOUS**). Un Rispetto alto rende credibile la pace con i capi dayak e mette Brooke in condizione di mantenere la parola.

---

## 8. Incoerenze e punti da decidere

### Ancora aperti (dopo la revisione di coerenza)

Nessuno. I sette punti elencati nella prima revisione sono stati chiusi (vedi sotto). Restano le decisioni di fondo (fedeltà a Salgari, tono, verifica storica, lunghezza dei capitoli, formato dei dati), che non sono incoerenze del testo.

### Chiusi nella revisione di coerenza

**Chiusi dopo la revisione (cinque punti):**
- **Offerta senza capi (C11_CHIEFS = C):** il prezzo è il disarmo delle tre fregate da corsa: Flotta -3 e Falchi -3 se Sandokan accetta (capitolo 11). Nessuno è tradito, tutti sono disarmati.
- **Confessione prima del disegno (C12):** nuova scelta `C12_CONFESSES` nella scena 4b (parlare per primo o tacere): D13 pagata prima della scoperta, oppure Marianna verso Sandokan -1.
- **Yanez non ferito (C12):** riga di variante nella scena 1 (la mano va al taschino interno, non alla spalla).
- **Figli di Giro-Batol (C15):** Rina (la grande), Jamal e Hasan (il piccolo), con la moglie Aminah.
- **Seme non ripresi (C7, C8, C9, C11):** cinque epiloghi minori nel capitolo 16 (Karim, Ismail, Arung, Panglima Ladi, la madre di Sandokan).

**Chiusi nelle revisioni precedenti:**

- **Interessi:** confermata la convenzione (atto I da inizio capitolo 5, atto II dopo l'11, con riduzioni protette).
- **P1 e P2 (prologo):** restano colore, senza conseguenze meccaniche.
- **Concessione A (capitolo 6):** gestita nei capitoli 10, 12, 15 e 16.
- **Partenza anticipata (capitolo 10):** il capitolo 12 non conta sull'acquerello né sulla scena 7.
- **Legame senza tetto:** convenzione accettata (calcolato senza tetto durante il capitolo 10, poi riportato a +3).
- **Reeve e Ismail sul *Cormorant*:** assunto. Reeve è con Harcourt anche nel 13 (corte marziale sospesa dall'inchiesta).
- **Orologio:** Harcourt lo posa sul tavolo (C8), lo rimette al polso (C9). Coerente fino ai finali.
- **"14 settembre":** data canonica della notte del *Meridian*. Tomás muore il 9 luglio (capitolo 14), due mesi prima.
- **"A. P.":** Aldous Pell. Rivelato nel capitolo 14.
- **Ricordo di Giro-Batol (C8):** tenuto, per fare del tradimento una tragedia e non una sorpresa.
- **Crane:** a Mompracem (C10), testimone possibile nel Capitano (C16).
- **Yanez e Anne:** Yanez lo dice a Marianna alla fine del capitolo 12.
- **Panglima Ladi, Kitto, Hallam, Harcourt:** il luogo del finale è la *Resolute* (capitolo 16).
- **Tetto del Rapporto (C12):** la rottura è un flag (RELATION_BROKEN).
- **"Ho ucciso Anne" (C12):** il capitolo 14 non la riprende; Marianna è fuori scena. Va bene.
- **Finali e prove:** la matrice (`matrice_finali.md`) sostituisce le condizioni sparse.
- **Soglia di La Tigre:** rivista dopo il conteggio.
- **Luna piena:** giorni coerenti (C11 dieci, C12 dieci, C13 tre, C14 due, C15 uno, C16 zero).
- **D10 riaperta (C15):** accettata come eccezione, e scritta nel documento principale.
- **Prau veloce usato due volte (C15):** corretto: la barca veloce va a Daeng Pawe, il prau grande a Kirana.
- **Rambai (C15):** non compare nel capitolo 16: va bene.
- **Umori:** conteggio fatto (matrice, sezione 10).

### Risolti dal capitolo 10

- **D12 e D10, piedistallo o cassaforte:** scena 1 (aperta con cera o sigillo rotto, registro portato via, copiato o lasciato).
- **Cofanetto consegnato a Pell:** scena 1 (piedistallo vuoto, Fenwick).
- **C7_ANSWER = D, Marianna sa già:** scene 4 e 7 (varianti dedicate).
- **Crane trattenuto, dove è:** nell'infermeria di Mompracem (scena 3).
- **Capitolo 5 e 9, "Domani":** corretto, rimanda al capitolo 9.

---

## 9. Stato derivato alla fine del capitolo 15

Variabili che non sono scelte ma che il capitolo 11 e i successivi leggono.

| Variabile | Valori | Da dove |
|-----------|--------|---------|
| **LOG_POSSESSION** | originale con Marianna / copia con Marianna / solo memoria / nessuno | C10_LOG, C6_CONCESSION |
| **BROOKE_KNOWS_MARIANNA_KNOWS** | sì (originale mancante, sigillo rotto) / no | C10_LOG = A o C10_OPENING = B |
| **MARIANNA_KNOWS_MERIDIAN** | vero se C7_ANSWER = D o C10_D13 = A; parziale se C10_D13 = B; falso altrimenti. **Dopo il capitolo 12: sempre vero** | C7, C10, C12 |
| **MARIANNA_KNOWS_BROOKE_READ** | vero se C6_BOX_OPENED = sì | C10 scena 1 |
| **DAENG_STATE** | libero / sorvegliato / picchiato | C10_DAENG (solo se accusato) |
| **YANEZ_KNOWS_ANNE** | vero | C10 scena 3 |
| **GIRO_SEEN** | Sandokan avvertito / nessuno lo sa / Giro-Batol sa di essere stato visto | C10_GIRO |
| **CRANE_TALKED** | vero (solo se Crane trattenuto) | C10 scena 3 |
| **BOND** | complicità / distanza / partenza anticipata | C10 scena 6 |
| **RAMBAI_GRUDGE** | vero se C10_DAENG = A | C10 |
| **OFFER** | accettata / rifiutata / sospesa (luna piena) | C11_ANSWER |
| **CHIEFS_HANDED_OVER** | tre / uno / nessuno (solo se OFFER = accettata) | C11_CHIEFS |
| **ARMS_CLAUSE** | pubblicazione / ispettore / niente | C11_ARMS |
| **BROOKE_TOLD_SCHOONER** | vero / falso | C11_TRUTH |
| **BROOKE_KNOWS_MARIANNA_HAS_LOG** | confronto avvenuto / non sospetta | C11_LOG_CONFRONTATION |
| **PELL_FURIOUS** | vero se Credito complessivo < 0 o C11_TRUTH = A o C11_ARMS = A | C11, sezione 7 |
| **PANGLIMA_LADI** | ha tre giorni / non coinvolto | C11_PANGLIMA |
| **MARIANNA_LEANING** | Harcourt / Sandokan / indecisa | C11_KITTO |
| **KITTO_TALKED_WITH_MARIANNA** | vero | C11 scena 5 |
| **FULL_MOON** | scadenza al C16, in tutti i rami (firma / ultimo giorno / scadenza) | C11, C12 |
| **RAMBAI_BREAKS_AWAY** | vero se OFFER = accettata | C11 → C15 |
| **YANEZ_DRAWING** | lo ha detto a Sandokan / lo ha dato a Marianna / lo ha nascosto | C12_DRAWING |
| **DRAWING_DISCOVERY** | dalla mano di Yanez / sul tavolo di Sandokan / nel cappotto | C12_DISCOVERY |
| **SANDOKAN_KNOWS_DRAWING** | vero se C12_DRAWING = A, oppure scoperto durante 4b/4c | C12 |
| **MARIANNA_HAS_DRAWING** | vero | C12 scena 4 |
| **MARIANNA_READ_BACK** | vero (sempre) | C12 scena 4 |
| **RELATION_BROKEN** | rotta / ferita aperta | C12_CONVERSATION |
| **LOG_GIVEN_TO** | Sandokan / Harcourt / Brooke / nessuno | C12_LOG |
| **YANEZ_SAID_ANNE** | vero (sempre) | C12 scena finale |
| **WATERCOLOR** | con Sandokan (appeso) / non consegnato / lasciato in mare (quello della scena finale) | C10, C12 |
| **LEDGER_A** | Harcourt (condiviso con Sandokan) / Sandokan / perduto | C13_CLASH (o C13_APPROACH = B forza "perduto") |
| **PAGE** | letta ad alta voce / saltata / strappata | C13_PAGE |
| **PELL_ORDER** | in mano a Sandokan / non recuperato | C13_ARRIVAL = B |
| **HARCOURT_BREAK_WITH_NAVY** | vero se C13_CLASH = A | C13 |
| **HARCOURT_COMMAND** | perduto (sospeso, in attesa di giudizio) | C9, C13 |
| **REEVE_STATE** | ok (esito A) / ferito (esito B) / ucciso (esito C con Falchi) | C13 |
| **CRANE_USED** | vero se Crane è vivo e ha parlato (C1_CRANE = A o B) | C13 scena 1 |
| **FULL_MOON** | un giorno alla fine del C15 | C11-C15 |
| **YANEZ_KNOWS_TOMAS** | vero (sempre, dalla busta) | C14 scena 1 |
| **SANDOKAN_KNOWS_TOMAS** | vero se C14_TELLS = A, altrimenti dalla scena 3 | C14 |
| **PELL_AP_REVEALED** | vero (sempre): Pell ha comprato i 47 nel 1821 | C14 scena 3 |
| **KITTO_ALIVE** | vivo e muto (PELL_FURIOUS = falso) / morto (PELL_FURIOUS = vero) | C14 scena 4 |
| **WHITLOCK** | morto (due giorni dopo la partenza del *Meridian*) | C14 scena 4 |
| **MOON_ATTACK** | previsto (C14_PELL_OFFER = B) / sospeso (A) / in attesa (C) | C14 |
| **DELEGATE_TO_YANEZ** | possibile (Sandokan verso Yanez >= 0 e D1 non rotta) / non possibile | C14_FORGIVENESS |
| **TOMAS_LETTER** | in tasca a Sandokan | C14 scena 5 |
| **D1_FINAL_STATE** | pagata / aperta / rotta | C9, C13, C14 |
| **GIRO_FAMILY** | salva / persa / non tentata | C15_RESCUE |
| **TRAP_ACTIVE** | vero se C15_GIRO = C e GIRO_FAMILY = salva | C15 |
| **GIRO_BATOL_STATE** | alleato (A con famiglia salva) / spezzato (A, persa) / esiliato / prigioniero / morto | C15_GIRO, C15_PENALTY |
| **KIRANA_STATE** | resta / parte per Penang | C15_KIRANA |
| **MARIANNA_ARRIVES** | di persona (A) / biglietto in ritardo (B) / non avvisa (C) | C15_MARIANNA |
| **HALLAM_FLEET** | sei navi, a un giorno | C15 |
| **DEFENSE** | passaggio difeso / civili evacuati / trattativa | C15_COUNCIL |
| **H1 (aggiornato)** | Marianna se C15_LOG_RETURNED = sì | C15 scena 4 |
| **D10 (eccezione)** | torna aperta se C15_LOG_RETURNED = sì | C15 |
| **RAMBAI_BREAKS_AWAY** | vero se OFFER = accettata (si stacca nel consiglio) | C11, C15 |
