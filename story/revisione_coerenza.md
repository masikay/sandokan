# REVISIONE DI COERENZA (dopo il capitolo 16)

Documento di servizio. Riassume i controlli fatti sui 16 capitoli, sul documento principale, su `variabili.md` e su `matrice_finali.md`, le correzioni applicate e ciò che resta aperto.

**Dimensioni del testo:** 16 capitoli per circa 67.000 parole (da 2.900 del capitolo 4 a 5.600 del capitolo 10), più 20.800 parole di documenti di servizio.

---

## 1. Controlli meccanici (esito)

| Controllo | Esito |
|-----------|-------|
| Trattini lunghi (regola dell'utente) | 0 in tutti i file |
| Voci del Registro oltre D18 | nessuna |
| Definizioni dei debiti uguali in tutti i capitoli | sì (D1-D18) |
| Nomi dei personaggi in conflitto | uno trovato e corretto (Siti: bambina della scuola nel capitolo 10, moglie di Giro-Batol rinominata Aminah nel 15) |
| Rimandi "cap. N" nei "fili aperti" dei capitoli 1-9 | tutti controllati; quattro obsoleti, corretti |
| Cronologia interna | 1821, 1828, 1848 e le età (Sandokan 32, Kirana 35, Harcourt 44, Pell 50, Brooke 45) tornano |
| Conto alla rovescia verso la luna piena | corretto (C11 dieci giorni, C12 dieci, C13 tre, C14 due, C15 uno, C16 zero) |

---

## 2. Correzioni applicate nei capitoli

| Dove | Cosa |
|------|------|
| Capitolo 7 | "fili aperti": il registro di Kampung Lompo è in mano a Sandokan, non a Kirana. Arung non ricompare (segnato come colore). |
| Capitolo 8 | "fili aperti": Kitto torna nei capitoli 11 e 14 (non 12 e 13). Il ricordo della madre di Sandokan non è ripreso (segnato). |
| Capitolo 9 | "fili aperti": Karim e Ismail non ricompaiono; Reeve e Hallam tornano nei capitoli 13 e 16. Reeve: corte marziale sospesa dall'inchiesta. |
| Capitolo 13 | D16 resta pagata se i Falchi vanno alla secca (Brooke -2, firma condizionata). Le due scelte con D1 già pagata (avviso, pagina) non esistono: battuta e lettura ferma. |
| Capitolo 14 | Conto alla rovescia: due giorni (prima: tre). Hallam giudica Harcourt "alla luna". |
| Capitolo 15 | Luna piena "domani notte" (prima: tra due giorni). La barca veloce va a Daeng Pawe, il prau grande a Kirana (prima: lo stesso prau due volte). Wife: Aminah. |
| Capitolo 16 | Il fuso è fissato: sulla *Resolute*. Soglia di La Tigre rivista. Opzione C della fusione corretta. |

## 3. Correzioni applicate nel documento principale (`il_debito_di_mompracem.md`)

- **Pell** (scheda del personaggio): ora è "A. P." (ha comprato i quarantasette nel 1821) e ha mentito su Tomás (promessa a un morto). Prima: "ha mantenuto la parola a modo suo".
- **Kirana** (scheda): consegna il documento a Sandokan nel capitolo 7, e nel 15 scopre che la madre potrebbe essere tra i sette ancora vivi.
- **Storia d'amore, tappa 5:** ora distribuita nei capitoli 12, 15, 16.
- **Registro del faro (sezione 5b):** il secondo registro è la copia di Whitlock (capitolo 13).
- **Tabella dei colpi di scena:** cinque righe corrette (lettera di Marianna, armi della Compagnia, Pell e il *Meridian*, Tomás, Giro-Batol).
- **Tabella dei debiti:** nove colonne "Si chiude" riscritte per riflettere i capitoli 9-15.
- **Condizioni dei finali:** rimando alla matrice, con La Cenere come quinto esito.
- **Prossimi passi:** aggiornati (revisione, tono, verifica storica, formato dei dati).

---

## 4. Raggiungibilità dei finali (verifica logica)

Per ogni finale ho controllato che le condizioni necessarie possano essere vere insieme, usando le fonti di variabili di `variabili.md`.

| Finale | Percorso minimo | Esito |
|--------|-----------------|-------|
| **La Tigre** | Riso alle famiglie (C1 A), assalto al convoglio (C5 A), rifiuto (C11 B), registro a Sandokan (C12 A) con originale, furto del libro (C13 B), perdono a Giro-Batol (C15 A), difesa (C15 A). Umori: Famiglie 2, Falchi 3 (soglia rivista: sì). Harcourt verso Sandokan >= 0. | Raggiungibile |
| **La Volpe** | Accetta (C11 A), registro a Brooke (C12 C), non va alla secca. Brooke verso Sandokan >= 1 (C3 B, C11 A). | Raggiungibile |
| **Il Capitano** | Registro a Harcourt (C12 B), alleanza alla secca (C13 A), Crane vivo (C1 A o B), Harcourt verso Sandokan >= 1. | Raggiungibile |
| **Il Debito** | Confessione completa (C9 C o C13 PAGE A), D3 e D5 convertite (C8 A, A), D13 pagata (C7 D o C10 A), D4 pagata, D17 non rotta, RELATION_BROKEN = ferita aperta (C12 B), Harcourt >= 1, Brooke >= 1, Sandokan verso Yanez >= 0. Cinque tra D1, D3, D4, D5, D13 bastano. | Raggiungibile |
| **La Cenere** | Qualunque percorso che non soddisfi nessuno dei precedenti. | Raggiungibile (anche per errore) |

**Nessun vicolo cieco.** In ogni caso c'è almeno un finale raggiungibile. Anche con D1 rotta (C14 B), con il libro perduto (C13 C o C13_APPROACH B) o con il cofanetto consegnato a Pell (C6 A), restano La Volpe e La Cenere, e in alcuni casi Il Debito.

---

## 5. Punti aperti: chiusi

I cinque punti rimasti dopo la prima revisione sono stati chiusi:

1. **Offerta senza capi (capitolo 11):** il prezzo è il disarmo delle tre fregate da corsa. Se Sandokan accetta, Flotta -3 e Falchi -3. Nessuno è tradito, tutti sono disarmati.
2. **Confessione di Sandokan (capitolo 12, 4b):** nuova scelta `C12_CONFESSES` (parlare per primo o tacere).
3. **Yanez non ferito (capitolo 12, scena 1):** riga di variante (la mano va al taschino interno).
4. **Figli di Giro-Batol (capitolo 15):** Rina, Jamal, Hasan e la moglie Aminah.
5. **Seme non ripresi:** cinque epiloghi minori nel capitolo 16 (Karim, Ismail, Arung, Panglima Ladi, la madre di Sandokan). Il flag del capitolo 16 era già nella tabella.

Nessun punto aperto di coerenza resta nel testo.

## 6. Decisioni di fondo (stato)

| Decisione | Stato |
|-----------|-------|
| Fedeltà a Salgari | Fatta. Tre riferimenti nel capitolo 3 (la Perla di Labuan, la Tigre della Malesia, Lord Guillonk). Pagina `salgari_cosa_abbiamo_cambiato.md`. |
| Tono | Misurato; dodici lampi di leggerezza approvati e inseriti nei capitoli 10-16 (`lampi_di_leggerezza.md`). |
| Verifica storica | Fatta, `note_storiche.md`. Corretta la lettera di Hume (capitolo 6). Faro e compensi "a peso" dichiarati fiction. |
| Lunghezza | Decisa: nessun taglio; la scena (massimo 900 parole) è l'unità del motore. |
| Formato dei dati | Definito (`formato_dati.md`), pilota sul capitolo 3 convertito e validato. |

---

## 7. Incoerenze trovate dal test del formato (capitolo 5)

La prova delle condizioni sul capitolo 5 ha fatto emergere due difetti che la lettura non aveva visto.

1. **La variante "Harcourt ha rifiutato" contraddiceva il capitolo 4.** Nel capitolo 4 il rifiuto di Harcourt non salva il villaggio (lo incendia Beaumont). Il capitolo 5 mostrava invece una *Vigilant* che se ne andava senza sparare e nessun superstite. Corretto: ora Tamar racconta il rifiuto e il fuoco, e Pulau Nyiur brucia lo stesso.
2. **La via di mezzo (capitolo 4, scelta C) non aveva testo nel capitolo 5.** Aggiunte battute per Tamar e per Sandokan.

**Metodo.** Le condizioni scritte esplicitamente (`@if`) costringono a decidere cosa accade in ogni ramo. Per questo conviene convertire i capitoli 10-15 anche solo per vedere i rami mancanti.
