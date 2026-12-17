# Relazione Tecnico-Scientifica Ufficiale e Guida Discorsiva alla Presentazione
## *U-10Zr Metallic Fuel for Sodium Fast Reactors — Materials Selection, Degradation Mechanisms & Cladding Trade-Off*

- **Corso:** `01TVMXY / 01TVMND` — *Advanced Materials for Nuclear Applications (A.Y. 2026/27)*, Politecnico di Torino
- **Autore:** Davide Rapallo (`Matricola s324486`, `s324486@studenti.polito.it`)
- **Contesto del Caso Studio:** Simulazione industriale nel ruolo di *Fuel Materials R&D Engineer* presso **Oklo Inc.** (reattore veloce raffreddato a sodio **Aurora SFR**)
- **Sorgente bloccata del deck:** `src/web-deck/U10Zr_Metallic_Fuel_SFR.html` (**14 slide attive** di default tramite `DISABLED_SLIDES = ["legacy-db"]` in `deck.js`, più **1 slide opzionale di backup** `legacy-db` analizzata in Appendice A)
- **Base documentale verificata:** 16 riferimenti primari (`[1]–[16]`, PDF verificati in `reference_pdfs/`), 13 fonti supplementari di backup (`[Extra-01]–[Extra-13]` in `content/extra-backup-sources.md`), tabella dati bloccata (`content/data-tables.json`) e letteratura scientifica internazionale ufficiale per i meccanismi fisici fondamentali.

---

# PARTE I — Architettura Logica del Discorso e Matrice Master delle Domande

Prima di addentrarci nella trattazione discorsiva completa, è fondamentale esplicitare **la struttura logica concatenata** dell'intera presentazione e la **griglia sistematica delle domande** (*"perché succede questo?", "cosa vediamo esattamente nell'immagine/grafico?", "quale fenomeno ci aspettavamo e perché?", "dove è verificato nelle fonti?"*) che guideranno l'esposizione di ogni singola slide.

## 1. Filo Conduttore Causale dell'Intera Presentazione (Catena Logica Slide 1 → Slide 14)

La presentazione non è una raccolta scollegata di nozioni sui materiali nucleari, ma un **percorso ingegneristico lineare causa-effetto** strutturato esattamente come un dossier di qualifica combustibile secondo la metodologia NRC (`NUREG-2246` / `NUREG/CR-7305`):

1. **Contesto e Requisiti (Slide 1–2):** Definiamo *chi siamo* (Oklo Aurora, 15–75 MWe, SFR a piscina), *dove operiamo* (`400–650 °C`, `100–200 dpa`, bassa corrosività del sodio purificato rispetto a LFR/MSR) e *perché* scegliamo un combustibile metallico anziché ceramico MOX (alta densità di metalli pesanti, conducibilità termica ~10× superiore, sicurezza passiva).
2. **Architettura di Riferimento e Manifattura (Slide 3–4):** Traduciamo i requisiti in una geometria di barra concreta (`NUREG/CR-7305`: `U-10Zr`, bond in sodio liquido, `75%` smeared density, plenum `1.4×`, guaina `HT9` da `6.9 mm` OD / `0.6 mm` spessore) e dimostriamo *come si fabbrica e si controlla* in modo ripetibile (`injection casting` in stampi di quarzo rivestiti di `ZrO₂`, saldatura `GTAW/TIG` con `PWHT` localizzato a `~750 °C`, `Na-bonding` a `500 °C`, controlli non distruttivi `ECT/UT`, radiografia X e test di tenuta a elio).
3. **Metallurgia Intrinseca del Combustibile (Slide 5):** Prima di accendere il reattore, spieghiamo *perché* proprio `U-10 wt% Zr` (`22.5 at% Zr`): diagramma di fase binario, transizioni allo stato solido (`617`, `662`, `693`, `~730 °C`), innalzamento del solidus a `~1248 °C` e accesso alla fase isotropa `γ-BCC` al centro caldo della barra.
4. **Evoluzione In-Pile del Combustibile (Slide 6):** Accendiamo il reattore: il gradiente termico radiale guida la ridistribuzione dello Zr verso il centro caldo (`γ`), lo swelling da gas di fissione (`~30–33%`) chiude il gap a `1–2 at%` BU e apre una porosità interconnessa che sfoga il `70–80%` dei gas nel plenum (spiegando retroattivamente il `75%` SD e il plenum `1.4×` di Slide 3!). Nei pin basati su sodio, il sodio infiltra i pori salvando `k_th`, ma apre un'**autostrada liquida** per i lantanidi verso la guaina.
5. **Degradazione Chimica all'Interfaccia — FCCI ed Eutettico (Slide 7):** La conseguenza diretta dell'infiltrazione di Na/Cs della Slide 6 è l'attacco dei lantanidi (`Nd, Ce, La, Pr`) sulla parete interna della guaina `HT9`: formazione di intermetallici fragili `Ln–Fe`, decarburazione (`FCCI CD`) e fase fragile `σ-FeCr`, che assottigliano lo spessore resistente (*wastage*). In condizioni stazionarie questo fissa il tetto `PICT ≤ 650 °C` (dimostrato dalle rotture `EBR-II X447` a `660 °C`); in transitorio, l'eutettico `U–Fe` (`U₆Fe + UFe₂`) a `~725 °C` genera liquefazione rapida.
6. **Selezione della Guaina Strutturale (Slide 8):** Per resistere a `100–200 dpa` senza collassare dimensionalmente, confrontiamo gli acciai austenitici `FCC` (`316SS / D9`) con i ferritico-martensitici `BCC` (`HT9`). L'HT9 vince nettamente sul void swelling (`<2%` a `200 dpa` contro il runaway `~1%/dpa` degli FCC), ma paga due compromessi fisici precisi: infragilimento a bassa temperatura (`<400 °C`, `ΔDBTT ≈ +155 °C`, comunque gestibile perché satura a `10–17 dpa` e resta molto sotto i `400 °C` operativi) e crollo del creep termico sopra `600–650 °C` (che converge esattamente con il limite FCCI della Slide 7!).
7. **Superare i Limiti — Le 4 Leve di Mitigazione (Slide 9):** Se `U-10Zr (Na) / HT9` è limitato da tre problemi precisi (**FCCI**, **rifiuto piroforico RCRA del sodio di bond**, e **creep HT9 >650 °C**), introduciamo 4 leve mirate: Barriere interne ID (`Zr/Cr/TiN`), Dopanti nella matrice (`Pd, Sn, Sb`), Geometria anulare He-bonded (`55%` SD, zero Na), e Guaina avanzata `9Cr-ODS` (`~700 °C`).
8. **Sintesi Decisionale, Roadmap e Chiusura (Slide 10–14 + Backup `legacy-db`):** Mettiamo tutti e 5 i concetti a confronto rigoroso (includendo il benchmark europeo `MOX / 15-15Ti`), definiamo una **Roadmap realistica a 2 Stadi** (`Stage 1A` immediato e licenziabile 2027–2030 → `Stage 1B` con barriera → *R&D Bridge* → `Stage 2` anulare He-bonded + `9Cr-ODS`), formuliamo 2 proposte ingegneristiche originali con i relativi colli di bottiglia critici, e consolidiamo glossario e bibliografia primaria verificata.

---

## 2. Tabella Master delle Domande di Esame e Verifica Tecnica (Slide per Slide)

| Slide | Titolo / Focus | Elementi Visivi & Grafici da Interpretare | Domande Fondamentali ("Perché?" & Q&A d'Esame) | Fonti Verificate |
| :---: | :--- | :--- | :--- | :--- |
| **S01** | **Cover** | Reticolo esagonale SFR + rendering Oklo Aurora | Perché un reattore veloce usa un reticolo esagonale compatto e non quadrato come i PWR? Perché il caso studio è ambientato in Oklo? | `[1]`, `[2]`, `[8]` |
| **S02** | **Mandate & Envelope** | 3 KPI Tile + Rendering Aurora + **Mappa 3D Materiali (Was et al. 2019)** | Perché i tre assi (T, dpa, corrosione) della Mappa 3D pongono l'SFR in un regime unico rispetto a Gen II/III, LFR e MSR? Perché `+48%` densità HM teorica diventa `~+30%` *in-pin*? In che modo espansione assiale, basso calore immagazzinato e piccolo *Doppler swing* garantiscono la sicurezza passiva (EBR-II SHRT-45R)? Cosa sono A3F, NSDA, PDSA, NUREG-2246 e NUREG/CR-7305? | `[1]`, `[2]`, `[8]`, `[9]`, `[11]`, `[Extra-01]`, `[Extra-02]` |
| **S03** | **Pin Architecture** | **Schema Vettoriale Sezione Longitudinale & Radiale** + Spec Sheet | Da dove esce geometricamente `4.94 mm` per `75%` SD in una guaina da `6.9 mm` OD / `0.6 mm` spessore? Perché il gap è `25%` ed è riempito di sodio liquido? Perché il plenum è `1.4×` il volume combustibile (molto più grande che nei LWR)? Perché il filo distanziatore elicoidale (*wire-wrap*) al posto delle griglie? Perché il PICT è bloccato a `650 °C`? | `[2]`, `[11]` |
| **S04** | **Fabrication & Joining** | **Flowchart 3 Stadi (1A–3C)** + **Disegno Giunto TIG (IAEA Fig. 3.4)** | Perché *injection casting* sotto vuoto (`<200 µm Hg`) in stampi di quarzo rivestiti di `ZrO₂`? Perché la tolleranza di densità è `+0.3 / -0.5 g/cm³`? Cosa fa il trattamento `Norm. 1050 °C / Temp. 750 °C` sull'HT9? Perché il sodio di bond richiede `O ≤ 100 ppm`? Perché il `PWHT` a `~750 °C` deve essere **localizzato sul lato plenum** PRIMA del `Na-bonding` a `500 °C`? Come funziona il giunto conico `2°` / `0.47 mm`? A cosa servono ECT/UT, raggi X e test He? Perché la `9Cr-ODS` non può essere saldata a TIG e richiede `PRW`? | `[2]`, `[7]`, `[16]` |
| **S05** | **U-10Zr Metallurgy** | **Ribbon 5 Fasi** + **Grafico a Barre U-10Zr vs MOX** + **Diagramma Binario U–Zr (Yao Fig. 1)** | Come si dimostra che `10 wt% Zr = 22.5 at% Zr`? Quali fasi cristalline si attraversano a `617`, `662`, `693` e `~730 °C` e quali reazioni invarianti avvengono? Perché `α-U` ortorombico è critico sotto irraggiamento mentre `γ-BCC` è isotropo? Perché `k_th` metallico (~32 W/m·K) è ~10× il MOX (~2–4) e cresce con T? Perché esattamente `10 wt%` Zr (compromesso tra solidus `1248 °C` vs diluizione fissile e liquidus >12–15 wt%)? | `[4]`, `[10]`, `[11]` |
| **S06** | **In-Pile Evolution** | **4 Step Sequenziali (01–04)** + **SEM-EDS PIE 6 Pannelli A–F (Yao Fig. 11, 3.3% FIMA)** | Perché lo Zr migra verso il centro caldo (effetto Soret / potenziale chimico)? Perché lo swelling del `30–33%` a `1–2 at%` BU non rompe la guaina e rilascia `70–80%` di gas? Cosa vediamo esattamente in ciascuno dei pannelli `A–F` (porosità fine al centro `UZr₂₊ₓ` vs pori giganti nell'anello esterno `α-U`, striscia a zigzag `Zr–Si`, accumulo di `Nd`)? Perché la figura è di un pin *anulare He-bonded* mentre lo step 04 parla di infiltrazione di Na nel pin baseline? Come l'infiltrazione di Na salva `k_th` ma innesca la Slide 7? | `[2]`, `[3]`, `[10]` |
| **S07** | **FCCI & Eutectic** | **Catena a 3 Stadi (01–03)** + **Metallografia Ottica EBR-II X447/A DP04 (Miao Fig. 2-1)** | Perché i lantanidi (`Nd, Ce, La, Pr`) attaccano l'HT9? Cosa rappresentano esattamente i 4 strati della metallografia (`CCCI CD`, `Unaffected HT9`, `FCCI CD`, `FCCI FP`) e perché le zone decarburate appaiono **bianche** all'attacco metallografico? Perché precipita `σ-FeCr` fragile? Perché i pin `DP70/DP75` di `X447` si sono rotti a `660 °C` imponendo il cap a `650 °C`? Qual è la reazione eutettica `U–Fe` (`U₆Fe + UFe₂`) a `~725 °C` e perché è catastrofica nei transitori? | `[2]`, `[3]`, `[5]`, `[12]`, `[13]`, `[Extra-12]`, `[Extra-13]` |
| **S08** | **Cladding: FCC vs HT9** | **Griglia 2×6 H2H** + **Grafico Void Swelling vs Dose** + **Curve Charpy ΔDBTT (Klueh Fig. 4)** | Perché gli austenitici `FCC` (`316SS`, `D9`, `15-15Ti`) vanno in breakaway swelling (`~1%/dpa`) dopo incubazione (`45–90 dpa`), mentre l'HT9 `BCC` resta `<2%` a `200 dpa` (bias dislocazionale, sink di lath/carburi)? Perché l'HT9 ha `ΔDBTT ≈ +155 °C` sotto `400 °C` (fase `α′` con `>9 wt% Cr`, sforzo di Peierls BCC) mentre gli FCC non hanno DBTT? Perché nel grafico Charpy l'energia massima è solo `~21 J` (`half-size specimens`) e perché `10 dpa` e `17 dpa` coincidono (saturazione)? Perché l'HT9 cede a creep sopra `600–650 °C` (recovery dei lath e coarsening di `M₂₃C₆`)? | `[2]`, `[6]`, `[14]` |
| **S09** | **Mitigation Levers** | **Griglia 2×2 con 4 Schemi Fisici Vettoriali** (Barrier, Dopants, Annular He, 9Cr-ODS) | Come differiscono `Zr-liner` co-estruso e `Cr/V/TiN` coating (trade-off adesione vs cricche da `H₂`, Oh 2024 / Yeo 2020–22)? Come immobilizzano i lantanidi `Pd, Sn, Sb` (`PdLn/Pd₄Ln₃`, `Sn–Ln`, `Ln₄Sb₃`) e perché `Sn` impoverisce meno lo Zr di `Pd`? Perché il sodio di bond è un rifiuto pericoloso **RCRA** e quali compromessi introduce il pin anulare He-bonded (`55%` SD, gap `<25–50 µm`, $k_{\text{He}} \ll k_{\text{Na}}$)? Come funziona la `9Cr-ODS` (`1–3 nm Y–Ti–O`, bowing di Orowan fino a `~700 °C`, intrappolamento di He all'interfaccia, `9Cr` anti-`α′`)? | `[7]`, `[10]`, `[15]`, `[16]`, `[Extra-03..11]` |
| **S10** | **Trade-Off Table** | **Tabella Comparativa a 5 Concetti** (Benchmark MOX + Rejected D9 + Stage 1A + 1B + Stage 2) | Perché il `MOX / 15-15Ti` non può usare il bond in sodio (reazione chimica `Na₃(U,Pu)O₄` espansiva!) ed è limitato dalla temperatura al centro e dallo swelling `>120 dpa`? Perché `316SS-D9` è scartato (`~10 at%` BU cap)? Qual è il guadagno netto tra Stage 1A (HT9 nudo) e Stage 1B (+ barriera)? Quali sono i veri limiti residui dello Stage 2? | `[2]`, `[3]`, `[4]`, `[7]`, `[15]` |
| **S11** | **Roadmap & R&D** | **Schema Roadmap a 2 Stadi + R&D Bridge** + **3 Box Decisione / Proposte / Bottlenecks** | Perché una strategia a 2 stadi (2027–2030 bare HT9 `≤620 °C`, `~10 at%` → `1B ~14 at%` → Stage 2 `~700 °C`, `>15 at%`) è l'unica realistica per l'NRC? **Proposta 01:** perché `PVD` fallisce su `ID 5.7 mm, L/D > 150` e perché lo strato duttile deve essere `≥20 µm` (`>7–10 µm` *fission-recoil range*) sopra un barrier `ALD`? **Proposta 02:** perché riciclare `Pd` dall'electrorefining di EBR-II funziona neutronica-mente in spettro veloce? **Bottlenecks:** perché il margine di soli `~25 °C` fino all'eutettico `725 °C` rende la barriera ID obbligatoria anche su `9Cr-ODS`, e che ruolo ha il reattore `TREAT` (INL)? | `[2]`, `[15]`, `[16]`, `[Extra-01..11]` |
| **S12–14** | **Glossary, Refs & Closing** | 39 Acronimi (3 colonne) + 16 Fonti Primarie + Chiusura & AI Disclosure | Definizione fisica rigorosa di ogni acronimo, mappatura delle fonti e sintesi conclusiva. | `[1]–[16]` |
| **App. A** | **Backup (`legacy-db`)** | 4 KPI Card (`>130k`, `1,262`, `~20 at%`, `660 °C`) + **Profilometria EBR-II X447/A vs BISON (`DP04`, `DP11`)** | Come è composto esattamente il database di `1,262` pin (`404` EBR-II + `858` FFTF)? Perché `EBR-II X429` ebbe 2 rotture senza invalidare il limite `370–615 °C`? Cosa mostra la profilometria `DP04/DP11` (picco `~1.5–2%` a `z/L ≈ 1.0`) e perché BISON riproduce i dati **solo** includendo il modello di degrado `FCCI/CCCI` (`F_degr`) e il modello `SCC`? | `[2]`, `[5]`, `[11]`, `[Extra-12]` |

---

# PARTE II — Relazione Discorsiva Completa Slide per Slide

---

## SLIDE 1 — Copertina: *U-10Zr Metallic Fuel for Sodium Fast Reactors*

### 1.1 Contesto del Caso Studio e Inquadramento Industriale
La presentazione apre inquadrando con precisione il perimetro accademico e applicativo del lavoro: **"U-10Zr Metallic Fuel for Sodium Fast Reactors — Materials Selection, Degradation Mechanisms & Cladding Trade-Off"**, sviluppato nell'ambito del corso *Advanced Materials for Nuclear Applications (A.Y. 2026/27)* del Politecnico di Torino. Il taglio metodologico adottato non è puramente descrittivo, ma si cala in una simulazione ingegneristica realistica (**Role-Play: Fuel Materials R&D Engineer presso Oklo Inc.**), ossia il ruolo di chi deve selezionare, giustificare e portare a qualifica regolatoria un sistema combustibile-guaina per un micro-reattore/SMR veloce commerciale di nuova generazione (**Oklo Aurora SFR**).

I quattro tag in copertina riassumono i quattro pilastri attorno ai quali ruota l'intera argomentazione:
1. **Oklo Aurora SFR** (la piattaforma industriale e il quadro normativo statunitense);
2. **U-10 wt% Zr Fuel** (la lega metallica binaria uranio-10% in peso zirconio);
3. **HT9 vs 9Cr-ODS** (la dialettica tra l'acciaio ferritico-martensitico qualificato per il breve termine e l'acciaio rinforzato per dispersione di ossidi per il lungo termine);
4. **Two-Stage Roadmap** (la strategia di implementazione graduale capace di conciliare licenziabilità immediata e prestazioni avanzate).

### 1.2 Lettura degli Elementi Grafici di Copertina
Sullo sfondo si intravedono due riferimenti visivi intenzionali e tecnicamente coerenti:
- Il rendering architettonico della centrale **Oklo Aurora Powerhouse**, che richiama l'obiettivo industriale reale del caso studio;
- Uno schema vettoriale del **reticolo esagonale del nocciolo SFR** racchiuso nel *core barrel* cilindrico, con un anello centrale di combustibile (*driver*, Anello 0 e Anello 1) circondato da un anello esterno di riflettore/blanket (Anello 2) e, all'interno dell'elemento centrale, la disposizione triangolare delle barre di combustibile.

> **Domanda d'esame ("Perché il nocciolo di un SFR ha geometria esagonale e non quadrata come nei PWR/BWR?"):**
> In un reattore ad acqua leggera (LWR), l'acqua funge sia da refrigerante sia da moderatore: è necessario mantenere un adeguato rapporto volume acqua/combustibile per termalizzare i neutroni, rendendo il reticolo quadrato (più aperto) ideale. In un **Sodium Fast Reactor (SFR)**, al contrario, si vuole evitare qualsiasi moderazione per mantenere lo **spettro neutronico il più duro (veloce) possibile** (energia media $\sim 0.1\text{–}0.5\ \text{MeV}$). Il reticolo **triangolare racchiuso in scatole esagonali (*hexagonal ducts*)** garantisce la massima frazione volumetrica di combustibile e la minima frazione di refrigerante possibile in uno spazio compatto, ottimizzando l'economia neutronica e la stabilità termo-idraulica ad alta densità di potenza.

*Ponte logico verso la Slide 2:* Stabilito il perimetro industriale e il ruolo R&D, il primo passo ingegneristico è tradurre la missione aziendale in **specifiche quantitative di esercizio** (potenza, temperatura, dose di danneggiamento) e giustificare la scelta fondamentale della classe di combustibile (metallico vs ossido).

---

## SLIDE 2 — Mandato Industriale e Inviluppo Operativo (*Industrial Mandate & Operating Envelope*)

**Takeaway chiave:** *Oklo's Aurora SFR operates at 400–650 °C & 100–200 dpa with high-density metallic fuel.*  
**Fonti primarie verificate:** `NUREG-2246` `[1]`, `NUREG/CR-7305` `[2]`, `Oklo Inc. / DOE-INL (2025–2026)` `[8]` (`[Extra-01]`, `[Extra-02]`), `Was, Petti, Ukai & Zinkle (2019)` `[9]`, `Crawford, Porter & Hayes (2007)` `[11]`.

### 2.1 Analisi dei Tre Box KPI Superiori

#### Box 1 — *Company Mandate (`15–75 MWe`)*
Il reattore **Oklo Aurora** è un SFR di tipo **a piscina (*pool-type*)**, cioè con nocciolo, pompe primarie e scambiatori intermedi immersi in un unico grande serbatoio di sodio liquido a pressione atmosferica (il che elimina tubazioni primarie pressurizzate soggette a LOCA e offre enorme inerzia termica). La famiglia commerciale Aurora copre la fascia **15–75 MWe** (dalle unità micro-modulari iniziali fino ai moduli da 50–75 MWe per data center e utenze industriali).

Sul piano regolatorio, il mandato di qualifica del combustibile è allineato a due documenti cardine della U.S. Nuclear Regulatory Commission (NRC):
- **`NUREG-2246` (Marzo 2022)** `[1]`: definisce il quadro regolatorio *goal-oriented* (orientato agli obiettivi) per la qualifica dei combustibili dei reattori avanzati non-LWR. Anziché imporre criteri prescrittivi pensati per l'UO₂ ad acqua leggera, stabilisce due macro-obiettivi: **G1 (*Fuel Manufacturing Specification*)** — dimostrare che il combustibile è fabbricato secondo specifiche controllate e ripetibili — e **G2 (*Safety Criteria*)** — dimostrare margini adeguati in esercizio normale, transitori operativi anticipati (AOO) e incidenti base di progetto (DBA), garantendo arresto sicuro e contenimento dei radionuclidi.
- **`NUREG/CR-7305` (Agosto 2023)** `[2]`: applica esplicitamente `NUREG-2246` al combustibile metallico `U-10Zr / HT9`, fungendo da "documento madre" che raccoglie l'inviluppo di progetto, le tolleranze costruttive e il database storico di qualifica.

#### Box 2 — *Core Operating Envelope (`≤ 650 °C • 100–200 dpa`)*
Questo box definisce le due sollecitazioni estreme cui è sottoposta la guaina nel nocciolo:
- **Temperatura massima della superficie interna della guaina in regime stazionario (`PICT` — *Peak Inner Cladding Temperature*):** fissata a **≤ 650 °C** (con finestra operativa complessiva del nocciolo tra **~400 °C** all'ingresso refrigerante e **650 °C** al punto caldo di uscita). Come dimostreremo rigorosamente nelle Slide 7 e 8, `650 °C` non è un numero arbitrario: è l'intersezione tra la soglia di degradazione chimica accelerata (`FCCI`, con rotture osservate in EBR-II `X447` a `660 °C`) e il tetto di resistenza a creep termico dell'acciaio `HT9`.
- **Dose di danneggiamento da neutroni veloci:** **100–200 dpa** (*Displacements Per Atom*). Un valore di `100–200 dpa` significa che, nell'arco della vita del combustibile nel nocciolo, **ogni singolo atomo del reticolo cristallino della guaina viene mediamente espulso dalla sua posizione reticolare da 100 a 200 volte** ad opera delle cascate collisioniali generate dai neutroni veloci! Si tratta di una dose di danneggiamento circa **5–10 volte superiore** a quella tipica delle guaine in Zircaloy dei PWR convenzionali (~15–20 dpa) e persino molto superiore a quella dei vessel LWR (<0.1 dpa).
- **Eredità sperimentale (*Heritage*):** L'intero inviluppo poggia sul patrimonio di irraggiamenti storici statunitensi condotti nei reattori veloci **EBR-II** (*Experimental Breeder Reactor-II*, presso INL, attivo 1964–1994) e **FFTF** (*Fast Flux Test Facility*, presso Hanford), che hanno fornito decenni di dati di *Post-Irradiation Examination* (PIE).

#### Box 3 — *Why Metallic Fuel (`~14.4 g_HM/cm³`)*
Perché scegliere la lega metallica `U-10Zr` invece dell'ossido misto `MOX` (`(U,Pu)O₂`), che ha una filiera industriale matura? Le ragioni fisiche sono due, entrambe quantitative e profonde:

1. **Densità di Metalli Pesanti (*Heavy Metal Density*, $\rho_{\text{HM}}$):**
   - La densità teorica (*Theoretical Density*, TD) di `U-10 wt% Zr` a temperatura ambiente è $\approx 16.0\ \text{g/cm}^3$ (`15.5–16.0 g/cm³` tra 650 °C e 20 °C, `[4]`). Poiché il 90% in peso è uranio (metallo pesante fissile/fertile) e il 10% è zirconio, la densità teorica di metallo pesante è:
     $$\rho_{\text{HM, theor}}^{\text{U-10Zr}} = 0.90 \times 16.0 \approx 14.4\ \text{g}_{\text{HM}}/\text{cm}^3$$
   - Confrontiamola con il `MOX` (`(U,Pu)O₂`): la sua densità teorica è $\approx 11.0\ \text{g/cm}^3$, ma gli atomi di ossigeno rappresentano circa il `11.8%` in massa ($M_{\text{U}}/(M_{\text{U}}+2M_{\text{O}}) \approx 238/270 \approx 0.881$), quindi la densità teorica di metallo pesante del MOX è solo:
     $$\rho_{\text{HM, theor}}^{\text{MOX}} = 0.881 \times 11.0 \approx 9.7\ \text{g}_{\text{HM}}/\text{cm}^3$$
   - Il guadagno teorico (*as-cast*) è dunque $(14.4 - 9.7)/9.7 \approx \mathbf{+48\%}$!
   - **Attenzione al confronto reale dentro la barra (*in-pin / smeared*)!** Come vedremo nella Slide 3, il combustibile metallico deve essere caricato con una *smeared density* (SD) del **75%** (lasciando un 25% di spazio radiale per lo swelling iniziale). Dunque la densità effettiva *smeared* di metallo pesante nella barra `U-10Zr` scende a $0.75 \times 14.4 \approx \mathbf{10.8\ \text{g}_{\text{HM}}/\text{cm}^3}$. Tuttavia, anche le pastiglie di MOX da reattore veloce non lavorano al 100% TD (tipicamente hanno ~85% di *smeared density*, cioè $0.85 \times 9.7 \approx 8.25\ \text{g}_{\text{HM}}/\text{cm}^3$). Ne consegue che, anche tenendo conto del gap del 25%, il combustibile metallico conserva un vantaggio reale *in-pin* di **~+30%** (`10.8` vs `~8.25 g_HM/cm³`)! In un reattore compatto come Aurora, una maggiore densità di metallo pesante (unita all'assenza di atomi leggeri moderatori come l'ossigeno `O`) produce uno **spettro neutronico più duro**, migliora il *breeding / conversion ratio* interno (riducendo la perdita di reattività col burnup e consentendo cicli lunghissimi senza ricarica) e riduce le dimensioni del nocciolo.

2. **Sicurezza Passiva Intrinseca (*Passive Safety: Axial Expansion & Low Stored Heat / Small Doppler Swing*):**
   - Questo è uno dei concetti fisici più importanti dell'ingegneria nucleare moderna, dimostrato sperimentalmente il **3 aprile 1986** nello storico test **EBR-II SHRT-45R** (*Shutdown Heat Removal Test*, *Unprotected Loss of Flow* — arresto totale delle pompe primarie e intermedie a piena potenza **senza inserimento delle barre di controllo**, `[11]` e dati ANL/IAEA). Il reattore si spense da solo, passivamente, senza alcun danno al combustibile!
   - **Perché il combustibile metallico è superiore al MOX nei transitori senza SCRAM (ULOF / ULOHS)?**
     - *Basso calore immagazzinato & piccolo "Doppler swing":* Grazie alla conducibilità termica ~10 volte superiore a quella del MOX (`~32` vs `~2–4 W/(m·K)`, Slide 5) e al bond in sodio liquido, il salto termico radiale dal centro alla superficie dello slug metallico è piccolissimo (**~150–200 °C**, contro **~1200–1500 °C** nel MOX ceramico!). Quando la potenza scende durante un incidente di perdita di portata o di pozzo freddo, la temperatura media del combustibile diminuisce. Poiché l'effetto Doppler (allargamento termico delle risonanze di assorbimento del `²³⁸U`) è negativo al riscaldamento, **quando il combustibile si raffredda inserisce reattività positiva**! Nel MOX, un raffreddamento di ~1200 °C inserisce una grande reattività positiva (*large Doppler swing*) che "combatte" contro lo spegnimento passivo del nocciolo; nel combustibile metallico, raffreddandosi solo di ~150 °C, l'inserzione positiva Doppler è minuscola (**small Doppler swing**)!
     - *Espansione termica assiale pronta:* Il combustibile metallico possiede inoltre un elevato coefficiente di dilatazione termica lineare ($\sim 18\text{–}20 \times 10^{-6}\ \text{K}^{-1}$). Non appena il nocciolo si riscalda in un transitorio, la colonna di combustibile si allunga assialmente (insieme all'espansione radiale della piastra di supporto), riducendo la densità del nocciolo e aumentando immediatamente la fuga dei neutroni (*neutron leakage*), generando un **feedback di reattività negativo pronto e intrinseco** che abbatte la potenza a zero!

### 2.2 Analisi del Contesto Industriale Oklo (`A3F` & `Licensing Basis`)
Sotto il rendering ufficiale della **Oklo Aurora Powerhouse** (`[8]`), il box informativo documenta lo stato reale della filiera Oklo al 2025–2026 (`[8]`, `[Extra-01]`, `[Extra-02]`):
- **A3F (*Aurora Fuel Fabrication Facility*) presso INL:** Impianto di fabbricazione del combustibile situato presso l'Idaho National Laboratory. Ha ottenuto l'approvazione del **NSDA** (*Nuclear Safety Design Agreement*, novembre 2025) e della **PDSA** (*Preliminary Documented Safety Analysis*, dicembre 2025) sotto l'egida DOE-INL, abilitando il percorso di fabbricazione basato sul **combustibile metallico riciclato di EBR-II** (recuperato via *electrorefining*) per il primo caricamento del nocciolo Aurora.
- **Licensing Basis NRC:** Nel **novembre 2026** (`ML26306A321 / ML26306A322`, `[Extra-01]`), Oklo ha sottomesso alla USNRC il Topical Report *Aurora Fuel Qualification Report, Revision 0*, espressamente strutturato su `NUREG-2246` e `NUREG/CR-7305` per qualificare il combustibile *Phase 0 (`U-10Zr`)* sfruttando specifiche, limiti di progetto e database di validazione BISON provenienti da EBR-II e FFTF (`[Extra-02]`).

### 2.3 Lettura Guidata della Figura — *3D Materials Map* (Was, Petti, Ukai & Zinkle, 2019 `[9]`)

#### Cosa vediamo concretamente nel grafico
L'immagine a destra è un diagramma tridimensionale a volumi colorati (adattato da Was et al., *J. Nucl. Mater.* 527, 2019 `[9]`) che mappa i regimi operativi di tutti i principali sistemi nucleari lungo tre assi ortogonali:
- **Asse verticale ($Z$):** *Temperature (°C)*, da `0` a `1400 °C`;
- **Asse orizzontale frontale ($X$):** *Displacement per atom (dpa)*, da `0` a `200 dpa` (danno da irraggiamento neutronico);
- **Asse di profondità ($Y$):** *Relative corrosion susceptibility* (indice qualitativo/comparativo da `0` a `10` della severità chimica del refrigerante rispetto ai materiali strutturali).

Nel cubo sono posizionati 9 volumi corrispondenti alle diverse tecnologie:
- **Generations II–III (verde piatto in basso a sinistra):** `~280–330 °C`, `0–~100 dpa` (i componenti interni del nocciolo fino a decine di dpa), corrosività bassa-moderata (`0–3`).
- **SCWR (magenta):** acqua supercritica (`~300–650 °C`, `0–~70 dpa`), corrosività intermedia.
- **VHTR (viola in alto a sinistra):** reattori a gas ad altissima temperatura (`~650–1000 °C`), dose neutronica bassa sulle strutture metalliche (`0–~25 dpa`), corrosività molto bassa (elio inerte).
- **GFR (giallo trasparente):** reattore veloce a gas (`~400–850 °C`, `~50–80 dpa`), corrosività bassa-moderata.
- **LFR (grigio scuro dietro):** reattore veloce a piombo/piombo-bismuto (`~500–800 °C`, `~60–150 dpa`), ma spostato molto indietro sull'asse corrosione (`~5–9`) per la forte dissoluzione chimica degli acciai (specie del Ni) in Pb/LBE liquido!
- **MSR (azzurro ampio):** reattore a sali fusi (`~500–750 °C`, `~80–200 dpa`), spinto all'estremo posteriore della corrosività (`fino a 10`) per l'attacco redox dei sali fluoruri/cloruri sul cromo delle leghe.
- **Fusion (arancione/ocra):** `~400–800 °C`, `~120–200 dpa` (più altissima produzione di He da reazioni `(n,α)` a 14 MeV).
- **TWR (freccia verde all'estrema destra):** *Traveling Wave Reactor*, che sfonda oltre i `200 dpa` (`350–550 °C`).
- **SFR (parallelepipedo rosso in primo piano, al centro-destra):** occupa la fascia **`~350–650 °C`**, si estende pesantemente in dose fino a **`~80–200 dpa`**, ma resta nella **fascia anteriore di corrosività medio-bassa (`~0–5`)**.

#### Quale fenomeno ci aspettavamo di vedere e perché lo vediamo così
Questa mappa dimostra visivamente il **vero collo di bottiglia fisico di un SFR**: rispetto ai reattori LWR di Gen II–III, il salto di temperatura (`+200–350 °C`) e soprattutto di **danno da irraggiamento (`100–200 dpa`)** è drastico, ma la corrosività lato refrigerante è **nettamente inferiore** a quella di LFR e MSR. Perché? Perché il **sodio liquido purificato** (con ossigeno controllato via *cold trap* a `<10 ppm` nel circuito primario) presenta una solubilità e una cinetica di dissoluzione degli elementi ferrosi molto contenute (CCCI limitato a ~15–20 µm di leggera decarburazione, come vedremo in Slide 7). Di conseguenza, il problema dominante della selezione dei materiali in un SFR non è la corrosione esterna del refrigerante, bensì **il rigonfiamento da vuoti (*void swelling*) a 100–200 dpa**, il **creep termico ad alta temperatura** e la **compatibilità chimica interna tra combustibile metallico e guaina (FCCI)**!

*Ponte logico verso la Slide 3:* Definita la finestra `400–650 °C / 100–200 dpa` e motivata la scelta del combustibile metallico, dobbiamo ora progettare l'architettura geometrica della barra di combustibile capace di sfruttare i vantaggi del metallo gestendone fin da subito il rigonfiamento e il rilascio di gas.

---

## SLIDE 3 — Architettura della Barra di Combustibile di Riferimento (*Reference Fuel Pin Architecture*)

**Takeaway chiave:** *75% smeared-density U-10Zr with Na bond and HT9 cladding accommodates early swelling.*  
**Fonti primarie verificate:** `NUREG/CR-7305` (Sec. 2.3 / Table III.b) `[2]`, `Crawford, Porter & Hayes (2007)` `[11]`.

### 3.1 Lettura Guidata dello Schema Vettoriale (Sezione Longitudinale e Radiale)
Lo schema vettoriale (redatto dall'autore sui parametri ufficiali `NUREG/CR-7305` `[2]`) è suddiviso in due viste complementari:

1. **Vista superiore — *Longitudinal Section (Schematic — Not to Scale)*:**
   - Mostra una barra commerciale tipica lunga **`~2.0–2.5 m`** complessivi, con una **colonna attiva di combustibile (`U-10 wt% Zr Fuel Slug`) lunga `~0.8–1.0 m`** (`91.4 cm` nel riferimento `FFTF / NUREG/CR-7305`, contro `34 cm` nello storico EBR-II, `[2]` p. 22).
   - Lo slug cilindrico (in blu) è racchiuso nella **guaina tubolare in acciaio ferritico-martensitico `HT9`** (grigio), sigillata alle due estremità da un **tappo inferiore (*Bottom HT9 End-Plug*)** e da un **tappo superiore (*Top HT9 End-Plug*)**.
   - Lo spazio anulare attorno allo slug e un piccolo battente superiore sopra la colonna combustibile (`~2.54 cm` nominali per `NUREG/CR-7305` p. 24) sono riempiti dal **bond in sodio liquido (*Liquid Na Bond*, giallo/ambra)**, che garantisce il contatto termico immediato al *Beginning of Life* (BOL).
   - Sopra la colonna di combustibile (oltre metà della lunghezza dell'intera barra!) si estende un enorme **Plenum per i gas di fissione (*Fission Gas Plenum*)** con un volume pari a **`1.4×` il volume dello slug di combustibile** (`Plenum-to-Fuel Volume Ratio = 1.4`).
   - All'esterno della guaina corre avvolto a spirale il **filo distanziatore elicoidale (*Helical Wire-Wrap Spacer*)**, anch'esso in `HT9` (per evitare dilatazioni termiche differenziali o swelling differenziale rispetto alla guaina!).

2. **Vista inferiore — *Radial Cross-Section (NUREG/CR-7305 Reference, in scala)*:**
   - Mostra i cerchi concentrici esatti della barra di riferimento:
     - **Diametro esterno guaina (`HT9 Cladding OD`):** **`6.9 mm`** (`0.69 cm` in `NUREG/CR-7305` p. 19);
     - **Spessore di parete guaina (`Wall thickness`):** **`0.6 mm`** → ne deriva un **diametro interno guaina (`Cladding ID`)** esatto di:
       $$\text{ID}_{\text{clad}} = 6.9 - 2 \times 0.6 = \mathbf{5.70\ \text{mm}}$$
     - **Diametro esterno dello slug combustibile (`Fuel Slug OD`):** **`~5.0 mm` (esatto `4.94 mm` per 75% SD)**. Verifichiamo matematicamente questa relazione geometrica fondamentale! La ***Smeared Density* (SD)** (densità "spalmata" planare/volumetrica del combustibile dentro la cavità interna della guaina) è definita come il rapporto tra l'area della sezione trasversale dello slug e l'area interna della guaina:
       $$\text{SD} = \left(\frac{D_{\text{fuel}}}{\text{ID}_{\text{clad}}}\right)^2 = \left(\frac{4.94\ \text{mm}}{5.70\ \text{mm}}\right)^2 = (0.8667)^2 = \mathbf{0.751 \approx 75\%}$$
       Viceversa, $\sqrt{0.75} \times 5.70\ \text{mm} = 4.936\ \text{mm} \approx 4.94\ \text{mm}$! Ecco perché in `NUREG/CR-7305` p. 19 il diametro as-fabricated è arrotondato a `0.5 cm` (`~5.0 mm`), mentre il valore geometrico esatto per `75% SD` con `ID = 5.70 mm` è `4.94 mm` (lasciando un **gap radiale** di $(5.70 - 4.94)/2 = \mathbf{0.38\ \text{mm}}$, equivalente esattamente al **25% dell'area interna** riempita da sodio liquido!).
     - All'esterno in alto a destra si vede la sezione circolare del filo `Helical Wire-Wrap Spacer`.

### 3.2 Analisi della Tabella Specifica (*Spec Sheet*) e dei Due Box Tecnici

| Parametro (`NUREG/CR-7305`) | Valore | Motivazione Fisica / Ingegneristica Profonda |
| :--- | :--- | :--- |
| **Fuel / Bond / Cladding** | `U-10 wt% Zr` / `Liquid Na` / `HT9` | Combinazione qualificata ad alta densità, elevata conducibilità e bassissimo void swelling. |
| **Fuel OD / Cladding OD** | `~5.0 mm` (`4.94 mm`) / `6.9 mm` (`0.6 mm` wall) | Geometria snella per smaltire alte potenze lineari senza superare limiti termici; spessore `0.6 mm` scelto per resistere sia a pressione interna (hoop stress) sia al *wastage* FCCI/CCCI fino a 10+ at% BU. |
| **Smeared Density** | **`75% max`** | **Il numero magico del combustibile metallico (lezione storica di EBR-II!).** I primi combustibili metallici ad alta SD (`85%`) rigonfiavano spingendo duramente contro la guaina e rompendola prematuramente per **FCMI** (*Fuel-Cladding Mechanical Interaction*) a soli 1–2 at% BU. Riducendo la SD al **75%**, lo slug ha a disposizione un volume libero pari a $(1 - 0.75)/0.75 = \mathbf{33.3\%}$ del proprio volume iniziale! Come vedremo nella Slide 6, proprio attorno al **`~30–33%`** di rigonfiamento volumetrico le bolle di gas di fissione si interconnettono formando pori aperti e sfogano il gas: lo slug tocca la guaina **proprio mentre si è ormai "sgonfiato" e reso spugnoso**, azzerando l'FCMI precoce! |
| **Plenum-to-Fuel Ratio** | **`1.4×` fuel volume** | Poiché la porosità interconnessa rilascia nel plenum il **`70–80%`** di tutti i gas di fissione (`Xe, Kr`) prodotti (Slide 6), la pressione interna della barra cresce linearmente con il burnup ($P = n R T / V_{\text{plenum}}$). Senza un plenum così capiente (`1.4×`, contro ~0.1–0.2× nei PWR dove il gas resta intrappolato nell'UO₂), la tensione circonferenziale (*hoop stress*, $\sigma_\theta = P r / t$) supererebbe rapidamente la soglia di creep dell'HT9 (`~60 MPa` a `600 °C`). |
| **BOL Peak LHGR / Burnup** | **`40–55 kW/m`** / **`10 at%` envelope** | **LHGR** (*Linear Heat Generation Rate*, potenza termica per unità di lunghezza della barra): `40–55 kW/m` è oltre il doppio della potenza media di un PWR (~18–20 kW/m), reso possibile dalla altissima conducibilità `k_th` del metallo e dal bond in sodio! L'inviluppo di qualifica di riferimento `NUREG/CR-7305` è fissato a **`10 at%` BU** (~95–100 GWd/MTHM, conservativo rispetto ai 14–20 at% già raggiunti in FFTF/EBR-II). |

- **Perché il *Helical Wire-Wrap* invece delle griglie distanziatrici dei LWR?** In un fascio esagonale compatto a passo triangolare stretto, il filo elicoidale offre minori perdite di carico idrauliche, induce un mescolamento turbolento trasversale (*swirling cross-flow*) del sodio liquido tra sottocanali adiacenti (riducendo gli hot-spot azimutali sulla guaina), previene vibrazioni indotte dal flusso e accomoda meglio eventuali lievi incurvamenti (*bowing*) da gradiente termico/flussi neutronici.
- **Box 1 (*Thermal & Mechanical Role*):** Riassume la sinergia tra i tre pilastri: il **bond in sodio liquido** ($k_{\text{Na}} \approx 60\text{–}70\ \text{W/(m}\cdot\text{K)}$ a 500–600 °C, circa **200 volte superiore** a quella dell'elio!) minimizza il salto termico $\Delta T$ attraverso il gap radiale di `0.38 mm` al BOL; la **`75%` SD** assorbe il rigonfiamento iniziale senza FCMI; il **plenum `1.4×`** contiene la pressione e l'hoop stress da gas di fissione.
- **Box 2 (*Interface Limit — Alert Ambra*):** Introduce la criticità centrale della barra: la temperatura massima interna della guaina in regime stazionario (**PICT**) è tassativamente limitata a **`650 °C`** per contenere contemporaneamente tre meccanismi di guasto che esploreremo nelle Slide 7–8: **creep termico dell'HT9**, **interazione chimica combustibile-guaina (FCCI)** e **rischio di liquefazione eutettica**.

*Ponte logico verso la Slide 4:* Ora che conosciamo l'anatomia esatta della barra, la domanda immediata che un ingegnere (o l'NRC secondo il Goal G1 di `NUREG-2246`) pone è: **come si fabbrica in pratica uno slug di U-10Zr, come si carica il sodio senza bolle, come si salda l'HT9 senza infragilirlo e come si certifica il 100% delle barre prima dell'irraggiamento?**

---
## SLIDE 4 — Fabbricazione, Na-Bonding e Saldatura (*Fabrication, Na-Bonding & Joining*)

**Takeaway chiave:** *Injection casting, Na-bond ECT/UT, and HT9 welding with PWHT govern pin quality.*  
**Fonti primarie verificate:** `NUREG/CR-7305` (Sec. 2.1, Tables 2-2, 2-3, 2-4) `[2]`, `IAEA-TECDOC-1689` (Fig. 3.4) `[7]`, `Seki et al. (2004)` `[16]`.

### 4.1 Lettura Guidata del Flowchart di Fabbricazione a 3 Stadi (Pannello Sinistro — Box `1A–3C`)

Uno dei vantaggi industriali enormi del combustibile metallico rispetto al MOX ceramico (che richiede macinazione polveri, pressatura, sinterizzazione a ~1700 °C e rettifica polverosa in *glovebox* schermate) è la possibilità di ottenere barre pronte in geometria quasi definitiva (*near-net-shape*) mediante **colata a iniezione sotto vuoto (*Vacuum Injection Casting*)**, processo collaudato su oltre `100,000` barre per EBR-II (`[2]` p. 21) e direttamente compatibile con l'automazione remota in cella calda per il combustibile riciclato (come nel progetto Oklo A3F).

#### STAGE 01 — *Vacuum Injection Casting of U-10 wt% Zr Slugs (`NUREG/CR-7305 Spec`)*
- **`1A. VIM Alloy Melting` (*Vacuum Induction Melting*):**
  - Si fonde la carica di uranio metallico + **10 wt% Zr** (con feedstock di zirconio ad alta purezza **`≥ 99.9%`**, `[2]` Table 2-3, e impurezze totali nel combustibile `< 2,000 ppm` per `C, Fe, N, O, Si, Y, Ta, Nb`).
  - **Perché il vuoto spinto `< 200 µm Hg` (`~27 Pa`) o atmosfera inerte Ar/He (`< 300 ppm` impurezze) per ogni operazione sopra `150 °C`?** Perché sia l'uranio sia lo zirconio sono metalli fortemente elettropositivi, piroforici e avidi di ossigeno e azoto! A caldo, tracce d'aria ossiderebbero l'uranio (`UO₂`) e soprattutto "sequestrerebbero" lo zirconio in inclusioni dure di `α-Zr(O,N)` (come confermato dall'Atom Probe Tomography di Yao et al. `[10]` p. 8, dove `~17.5 at% O` stabilizza inclusioni di Zr impoverendo la matrice circostante!), degradando l'omogeneità chimica e abbassando localmente il solidus.
  - Il crogiolo è tipicamente in grafite rivestita (es. `Y₂O₃` o `ZrO₂`) per evitare carburazione del fuso. La fusione a induzione garantisce anche un efficace rimescolamento elettromagnetico che omogeneizza la lega (fluttuazione longitudinale di Zr contenuta entro `~0.10 wt%`, ampiamente dentro la tolleranza `±1%` medio / `±1.5%` locale, `[2]` p. 23).
- **`1B. Quartz-Mold Cast` (*Pressurized Melt Injection*):**
  - Un fascio di tubi/stampi in **silice fusa (quarzo, `SiO₂`)** chiusi in alto viene immerso nel bagno fuso; si applica quindi una rapida **pressurizzazione con gas Ar** nella camera del forno, che spinge il metallo liquido verso l'alto dentro gli stampi per differenza di pressione, dove solidifica rapidamente in forma cilindrica calibrata (`4.94–4.98 mm` OD).
  - **Perché gli stampi in quarzo devono avere un rivestimento interno di `ZrO₂`?** Perché il fuso di `U-10Zr` (~1450–1500 °C durante la colata) bagnerebbe e reagirebbe chimicamente con la silice `SiO₂`, causando adesione meccanica e contaminazione da silicio (`Si`). Il film sottile di **`ZrO₂`** (zirconia, chimicamente stabile) funge da distaccante e barriera anti-reazione. *(Attenzione al collegamento diretto con la Slide 6: nonostante il rivestimento in `ZrO₂`, tracce residue di silicio dallo stampo di quarzo possono comunque penetrare localmente e co-segregare con lo Zr sotto irraggiamento, esattamente come vedremo nel pannello E della Figura 11 di Yao et al. in Slide 6!)*
- **`1C. Demold & Slug QA`:**
  - Gli stampi in quarzo vengono rotti meccanicamente (a temperatura ambiente in aria, dove lo slug è stabile se stoccato brevemente o in atmosfera secca con *dew point* `< -10 °C` per evitare idrurazione, `[2]` p. 24), gli slug vengono tranciati a lunghezza esatta (`91.4 ± 0.675 cm`) senza bisogno di costose rettifiche superficiali, pesati e misurati.
  - **Perché la tolleranza di densità è asimmetrica: `+0.3 / −0.5 g/cm³` (`[2]` p. 24)?** Perché nella solidificazione rapida in stampo è fisiologico avere minuscole cavità da ritiro interno (*shrinkage porosity*) che possono abbassare leggermente la densità apparente (fino a `-0.5 g/cm³`), mentre un eccesso di densità oltre `+0.3 g/cm³` indicherebbe un errore di composizione (carenza di Zr leggero / eccesso di U pesante!).

#### STAGE 02 — *Pin Loading, End-Cap Joining & Thermal Na-Bonding (`75% Smeared Density`)*
- **`2A. HT9 & Na Loading`:**
  - La guaina in acciaio **`HT9`** (`ASTM A826/A826M-95`) viene preparata nel suo stato metallurgico standard **Normalizzato e Rinvenuto (*Normalized & Tempered*, N&T): normalizzazione a `1050 °C` + rinvenimento a `750 °C`**.
  - **Perché proprio `1050 °C` e `750 °C`?** A `1050 °C` (sopra $A_{c3} \approx 820\text{–}850\ ^\circ\text{C}$) l'acciaio si trasforma completamente in austenite omogenea dissolvendo i carburi grossolani; il raffreddamento in aria trasforma l'austenite in **martensite a listelli (*lath martensite*, BCT)** ad altissima densità di dislocazioni (dura ma fragile). Il rinvenimento a **`750 °C`** (sotto $A_{c1} \approx 800\ ^\circ\text{C}$) rilassa gli sforzi interni, trasforma la matrice in ferrite/martensite rinvenuta BCC tenace e fa precipitare finemente carburi **`M₂₃C₆`** lungo i bordi dei listelli e dei grani ex-austenitici e carbonitruri **`MX`** (`V, Nb`) all'interno dei listelli — creando l'architettura microstrutturale che vedremo resistere a `200 dpa` nella Slide 8!
  - Dentro la guaina (con tappo inferiore già saldato) si inserisce una quantità dosata di **sodio purificato (`O ≤ 100 ppm`, `[2]` Table 2-4)** insieme allo slug `U-10Zr`. **Perché `O ≤ 100 ppm` (e `C ≤ 30 ppm`, `Cl ≤ 30 ppm`)?** Perché l'ossigeno disciolto nel sodio liquido è il principale catalizzatore della corrosione chimica degli acciai (`NaCrO₂`) e dell'ossidazione superficiale dello slug; inoltre il carbonio nel sodio altererebbe l'equilibrio di decarburazione/carburazione della guaina (CCCI/FCCI).
- **`2B. He Fill & End-Weld`:**
  - In camera sigillata in atmosfera di elio si esegue il **riempimento del plenum con elio (`~0.1 MPa`, circa 1 atm; volume `1.4×` il combustibile)** — gas inerte che non reagisce col sodio e funge anche da tracciante per la successiva prova di tenuta!
  - Si sigilla il tappo superiore tramite saldatura autogena **`GTAW / TIG`** (*Gas Tungsten Arc Welding / Tungsten Inert Gas*) per la guaina baseline `HT9` (mentre per la futura guaina `9Cr-ODS` di Stage 2 si dovrà sostituire il TIG con la saldatura allo stato solido **`PRW`** — *Pressurized Resistance Welding*).
- **`2C. PWHT & 500 °C Na Bond` (Sequenza Termica Critica!):**
  - **Passo 1 — `Local ~750 °C weld PWHT` (*Post-Weld Heat Treatment*) sul lato plenum:** Durante la saldatura a fusione TIG dell'acciaio martensitico `HT9` (`12% Cr, 0.2% C`), la zona fusa e la zona termicamente alterata (**HAZ**, *Heat-Affected Zone*) si fondono/riaustenitizzano e, raffreddandosi rapidamente all'aria/elio, si trasformano in **martensite fresca non rinvenuta**, durissima (`>400 HV`), fragile e suscettibile a cricche a freddo. È quindi **obbligatorio** eseguire un trattamento termico post-saldatura (**PWHT**) attorno a **`~750 °C`** (identico alla temperatura di rinvenimento originale dell'HT9!) per ritemprare la HAZ e restituirle duttilità.
  - **PERCHÉ il PWHT a `~750 °C` deve essere rigorosamente LOCALIZZATO all'estremità del plenum (lontano dallo slug di combustibile) e fatto PRIMA del Na-bonding?** Guardiamo avanti alla Slide 7: a **`725 °C`** scatta la **liquefazione eutettica `U–Fe`** tra lo slug `U-10Zr` e l'acciaio `HT9`!! Se riscaldassimo l'intera barra in forno a `750 °C` con il combustibile già a contatto/bagnato, distruggeremmo la barra fondendo l'interfaccia prima ancora di entrare in reattore! Con il riscaldamento induttivo/localizzato sul solo tappo superiore del plenum (a oltre un metro dallo slug), la HAZ si rinviene perfettamente mentre la zona combustibile resta fredda.
  - **Passo 2 — `500 °C Na bond` (Bonding termico):** Solo dopo la sigillatura e il PWHT si riscalda la barra a **`500 °C`** (con vibrazione o centrifugazione meccanica). **Perché `500 °C`?** Il sodio fonde già a `98 °C`, ma a bassa temperatura non *bagna* bene le superfici metalliche ricoperte da film sottili di ossido nativo; attorno a `500 °C` il sodio liquido riduce i film di ossido superficiali, bagna perfettamente sia lo slug sia l'interno dell'HT9, e la vibrazione fa risalire tutte le bolle di gas elio intrappolate fino al plenum, creando un anello continuo e privo di vuoti — restando al contempo ampiamente sotto le transizioni di fase `U–Zr` (`617 °C`) e l'eutettico `U–Fe` (`725 °C`)!

#### STAGE 03 — *Non-Destructive Bond & Closure Qualification (`100% Pin Inspection`)*
Ogni singola barra (100% della produzione, senza campionamento statistico per i difetti critici) supera tre controlli non distruttivi (NDE) complementari:
- **`3A. Eddy-Current / UT` (*Correnti Indotte / Ultrasuoni*):** Scansiona radialmente l'intercapedine anulare del bond in sodio. Le correnti indotte (ECT) sfruttano la forte differenza di conducibilità elettrica tra sodio liquido metallico e una bolla di gas elio. **Criterio di accettazione `NUREG/CR-7305` p. 24:** qualsiasi sacca di gas o area non bagnata (*unbonded void*) **non può superare `90°` di estensione circonferenziale**, perché un vuoto esteso bloccherebbe lo smaltimento del calore radiale creando un *hot-spot* locale sullo slug all'avviamento del reattore!
- **`3B. X-Ray Radiography` (*Radiografia a Raggi X*):** Verifica due parametri chiave: (1) la quota esatta del **menisco del sodio** sopra lo slug (`2.54 cm` sopra la colonna combustibile per `NUREG/CR-7305` p. 24, così che il sodio spostato dall'espansione dello slug o infiltrato nei pori non lasci mai scoperto l'apice del combustibile); (2) l'integrità volumetrica della **saldatura del tappo terminale** (assenza di porosità/inclusioni e spessore efficace di saldatura `≥ 80%` dello spessore di parete della guaina, `[2]` p. 25).
- **`3C. He Leak & Wire-Wrap`:** Controllo di ermeticità mediante **spettrometro di massa a elio** (sfruttando l'elio a `~0.1 MPa` intrappolato nel plenum al passo 2B per rilevare micro-perdite fino a `~10⁻⁸–10⁻⁹ atm·cm³/s`), seguito dall'avvolgimento e saldatura ai tappi terminali del **filo distanziatore elicoidale in HT9**.

### 4.2 Lettura Guidata della Figura — Disegno Giunto Tappo Terminale (*IAEA-TECDOC-1689, Fig. 3.4* `[7]`)

#### Cosa vediamo concretamente nel disegno tecnico
Il disegno CAD quotato in millimetri sulla destra mostra la geometria di accoppiamento di precisione tra il tubo guaina (a sinistra, in sezione tratteggiata) e il tappo terminale (a destra) per una classe rappresentativa di barre SFR (`6.60 mm` OD / `0.45 mm` spessore parete; notare che in nota esplicitiamo chiaramente che è la classe dimensionale IAEA Fig. 3.4, leggermente più snella del riferimento `6.90 mm / 0.60 mm` di `NUREG/CR-7305`, mentre la geometria del giunto è identica!):
- Il codolo del tappo che si inserisce dentro la guaina presenta una **conicità di `2°`** (*2° tapered interference fit*) e uno **scalino esterno di `0.47 mm`** (appena superiore allo spessore di parete del tubo di `0.45 mm`, così da offrire un piccolo sovrametallo controllato per la fusione autogena senza metallo d'apporto e centrare perfettamente l'asse del tappo eliminando interstizi!).

#### Analisi dei Due Mini-Box sotto il Disegno
- **Box Ambra — *HT9 Baseline Joining*:** Ribadisce la sequenza `2° interference fit` → `GTAW/TIG` in camera di He → `PWHT` localizzato a `~750 °C` lato plenum → `500 °C` Na-bonding.
- **Box Verde — *9Cr-ODS Upgrade Path* (`[16]`):** Anticipa un collo di bottiglia tecnologico cruciale della Stage 2: la saldatura a fusione `GTAW/TIG` **distrugge** gli acciai `9Cr-ODS`, perché la fusione del bagno liquido fa agglomerare, ingrossare (*coarsening*) e galleggiare in superficie i nano-ossidi di `1–3 nm` (`Y–Ti–O`), cancellando il rinforzo a creep nella saldatura! Occorre quindi la **saldatura a resistenza pressurizzata allo stato solido (*PRW*, Seki et al. 2004 `[16]`)**, che unisce tappo e tubo per riscaldamento Joule all'interfaccia sotto pressione assiale **senza mai raggiungere la fusione**, preservando intatta la dispersione nanometrica! *(Nota preziosa da Seki 2004 `[16]` p. 3: poiché i difetti PRW sono micro-cricche capillari non visibili ai raggi X classici usati per il TIG, la qualifica PRW richiede ispezione ad ultrasuoni UT dedicata!)*

*Ponte logico verso la Slide 5:* Ora che sappiamo come si costruisce la barra, entriamo **dentro la lega `U-10Zr` stessa**: qual è la sua metallurgia di base, perché proprio `10%` in peso di zirconio e quali fasi cristalline incontra dalla temperatura del refrigerante al centro caldo della barra?

---

## SLIDE 5 — Metallurgia della Lega U-10Zr e Comportamento di Fase (*U-10Zr Metallurgy & Phase Behavior*)

**Takeaway chiave:** *10 wt% Zr raises solidus >1200 °C and lowers isotropic γ-BCC onset in hot core center.*  
**Fonti primarie verificate:** `Janney (2018) INL/EXT-15-36520-Rev003` `[4]`, `Yao et al. (2023)` (Fig. 1) `[10]`, `Crawford, Porter & Hayes (2007)` `[11]`.

### 5.1 Conversione Fondamentale: Perché `10 wt% Zr` = `22.5 at% Zr`?
Nel diagramma di fase binario in figura l'asse orizzontale è espresso in **percentuale atomica (`at.% Zr`)**, mentre in ingegneria la lega è chiamata **`U-10 wt% Zr`** (percentuale in peso). Essendo lo zirconio (`M_Zr = 91.224 g/mol`) molto più leggero dell'uranio (`M_U = 238.03 g/mol`), un modesto `10%` in massa corrisponde a una frazione atomica più che doppia:
$$x_{\text{Zr}}(\text{at\%}) = \frac{10 / 91.224}{(10 / 91.224) + (90 / 238.03)} \times 100 = \frac{0.10962}{0.10962 + 0.37810} \times 100 = \mathbf{22.48\ \text{at\%} \approx 22.5\ \text{at\% Zr}}$$
Questo spiega immediatamente dove cade la linea tratteggiata verticale ambra nel diagramma di fase!

### 5.2 Lettura Guidata del Diagramma di Fase Binario U–Zr (*Yao et al., 2023, Fig. 1* `[10]`) e della Sequenza Superiore a 5 Nodi

#### Cosa vediamo concretamente nel diagramma di fase
Il grafico riporta la **Temperatura (`400–900 °C`)** sull'asse verticale in funzione del **contenuto atomico di Zr (`0–100 at.%`)** sull'asse orizzontale. Sull'asse sinistro (uranio puro, `0 at% Zr`) riconosciamo le tre fasi allotropiche dell'uranio solido:
- **`α-U`** (fino a `~668 °C`): reticolo **ortorombico** (`Cmcm`), fortemente anisotropo;
- **`β-U`** (`~668–776 °C`): reticolo **tetragonale complesso** (`P4₂/mnm`, 30 atomi per cella, duro e fragile);
- **`γ-U`** (oltre `~776 °C` fino alla fusione a `1135 °C`): reticolo **cubico a corpo centrato (`γ-BCC`)**, isotropo e duttile.

Sul lato ricco di Zr (a destra) si trovano la fase esagonale `α-Zr` e, nell'intervallo `~64–73 at% Zr` sotto i `617 °C`, il composto intermetallico ordinato **`δ-UZr₂`** (struttura esagonale tipo `AlB₂` / `C32`). Al centro-alto domina una cupola di **lacuna di miscibilità allo stato solido (`γ₁ + γ₂`)**, dove `γ₁` è una soluzione solida BCC ricca in U e `γ₂` è una soluzione solida BCC ricca in Zr, che convergono in un'unica fase continua **`γ-BCC`** sopra la cupola (`~740–750 °C` al picco a `~35 at% Zr`; `~722–730 °C` secondo i diversi set sperimentali in `[4]` pp. 38, 45).

Seguendo dal basso verso l'alto la **linea verticale tratteggiata a `22.5 at% Zr` (`U-10 wt% Zr`)**, leggiamo esattamente i **5 campi di fase** riportati nel *ribbon* superiore della slide:

1. **`< 617 °C` → `α-U + δ-UZr₂`:** Microstruttura bifasica (tipicamente lamellare nel combustibile colato e raffreddato lentamente), composta da matrice di uranio ortorombico `α-U` (con solubilità quasi nulla di Zr: `~0.1–0.2 wt%`, `[4]` p. 37) e lamelle intermetalliche di `δ-UZr₂`. È il regime delle zone più fredde e periferiche della barra.
2. **`617–662 °C` → `α-U + γ₂`:** A `617 °C`, l'isoterma orizzontale segna la trasformazione dell'intermetallico `δ-UZr₂` nella fase cubica ricca in zirconio `γ₂` (per via peritettoide/eutettoide).
3. **`662–693 °C` → `β-U + γ₂`:** A `662 °C` (leggermente sotto i `668 °C` dell'U puro), la fase `α-U` si trasforma in `β-U` tetragonale, coesistendo con `γ₂`.
4. **`693–~730 °C` → `γ₁ + γ₂` (*Miscibility Gap*):** A `693 °C` (reazione eutettoide a `~14 at% Zr`: $\beta\text{-U} + \gamma_2 \rightleftarrows \gamma_1$), scompare completamente la fase fragile `β-U` e la lega entra nella lacuna di miscibilità tra due fasi entrambe cubiche BCC a diversa composizione (`γ₁` ricca di U e `γ₂` ricca di Zr).
5. **`> ~730 °C` (*Single Phase*) → `γ-BCC` (Isotropo, riquadro verde):** Superato il confine della cupola di miscibilità attorno a `~730 °C`, l'intera lega è una **soluzione solida monofasica cubica a corpo centrato (`γ-BCC`)**. Si noti come l'aggiunta del `10 wt% Zr` **abbassi l'insorgenza della fase cubica `γ` rispetto ai `776 °C` dell'uranio puro**, rendendo accessibile il regime isotropo nel centro caldo della barra durante il normale esercizio SFR (`T_centerline ~ 700–760 °C`)!

### 5.3 Lettura Guidata del Grafico a Barre Comparativo (`U-10Zr` vs `MOX`) e dei Tre Box a Sinistra

#### Grafico a Barre — Conducibilità Termica e Densità (`U-10Zr` vs `MOX`)
1. **Conducibilità Termica (`k_th`) a `650 °C`:** **`U-10Zr (fresh/as-cast) ≈ 32 W/(m·K)`** contro **`MOX ≈ 2–4 W/(m·K)`** (quasi un ordine di grandezza, **8–10× superiore**!).
   - **Perché questa differenza abissale?** Nella lega metallica `U-10Zr`, il calore è trasportato prevalentemente dagli **elettroni liberi di conduzione** (legge di Wiedemann–Franz: $k_e = L \sigma T$), motivo per cui la conducibilità termica di `U-10Zr` **cresce** all'aumentare della temperatura (da `~16 W/(m·K)` a temperatura ambiente fino a `~32 W/(m·K)` a `650 °C`, `[4]`). Al contrario, il `MOX` è un ossido ceramico ionico isolante, in cui il calore viaggia solo tramite vibrazioni reticolari (**fononi**): all'aumentare della temperatura e del burnup, lo *scattering* fonone-fonone (processi Umklapp) e lo scattering sui prodotti di fissione abbattono `k_th` fino a `~2–4 W/(m·K)`, imponendo temperature al centro pastiglia superiori a `2000 °C`!
2. **Densità Massica e Densità di Metalli Pesanti (`Bulk & HM Density`):** **`U-10Zr: 15.5–16.0 g/cm³`** (`~16.0 g/cm³` a 20 °C, `~15.5 g/cm³` a 650 °C per dilatazione termica; **`~14.4 g_HM/cm³`**) contro **`MOX (100% TD): ~11.0 g/cm³` (`~9.7 g_HM/cm³`)**, confermando visivamente il **`+48% HM`** teorico già introdotto in Slide 2.

#### Mini-Box Proprietà Termofisiche (`Solidus, Liquidus, c_p`)
- **`Solidus ≈ 1248 °C (1521 K)` / `Liquidus ≈ 1355–1360 °C`** (`[4]` p. 45), contro il punto di fusione dell'uranio puro di soli **`1135 °C`**. Anche qualora la ridistribuzione dello Zr (Slide 6) svuotasse quasi completamente una fascia intermedia, il solidus locale rimane **`≥ 1135 °C`**, lasciando comunque oltre `350–400 °C` di margine rispetto alla temperatura operativa al centro (`~700–760 °C`)!
- **Calore specifico `c_p ≈ 248 J/(kg·K)` a `650 °C`** (`[4]`): contribuisce, insieme al basso $\Delta T$ radiale, al ridottissimo calore immagazzinato nella barra.

#### Box — *Role of 10 wt% Zr* (Perché esattamente `10 wt%` e non `5%` o `20%`?)
La percentuale di **`10 wt% Zr`** è un classico **ottimo ingegneristico multi-obiettivo**:
- **Guadagno termico e chimico (perché non `< 10 wt%`):** Lo Zr innalza il solidus di oltre `+110 °C` rispetto all'uranio puro (`1135 → 1248 °C`), abbassa l'accesso alla fase `γ-BCC` e **rallenta l'interdiffusione `U–Fe`** all'interfaccia con la guaina (lo Zr forma uno strato superficiale protettivo/rind ad alta affinità chimica che ritarda l'attacco del ferro).
- **Vincoli neutronici e di colata (perché non `> 12–15 wt%`):** Aumentare lo Zr oltre `12–15 wt%` produce due penalizzazioni immediate: (1) **diluisce la densità di atomi fissili/fertili di U**, costringendo ad alzare l'arricchimento in `²³⁵U` (avvicinandosi al tetto normativo/proliferativo del `< 20%` HALEU); (2) **impenna rapidamente la temperatura di liquidus** oltre `1450–1550 °C` (si veda la Tabella 6 in `[4]` p. 46: già a `40 at%` Zr il liquidus sfiora `1776 K = 1503 °C`!), rendendo impossibile la colata a iniezione negli stampi di quarzo (`SiO₂` rammollisce e reagisce violentemente col fuso ad alta temperatura!).

#### Box Verde — *Isotropy Advantage*
- **Perché `α-U` ortorombico è problematico sotto irraggiamento mentre `γ-BCC` è così favorevole?** L'uranio `α` ortorombico possiede una **forte anisotropia cristallografica**: ha dilatazione termica *negativa* lungo l'asse $b$ (`[010]`) e positiva lungo $a$ e $c$, e sotto irraggiamento da frammenti di fissione subisce una marcata **crescita anisotropa da irraggiamento (*irradiation growth*)** — i grani si allungano lungo `[010]` e si contraggono lungo `[100]`! Nei grani policristallini orientati casualmente, questa deformazione incompatibile ai bordi di grano apre micro-cavità (*cavitation/tearing*) e accelera lo swelling. Nella fase **`γ-BCC`** cubica, al contrario, tutte e tre le direzioni principali sono equivalenti: lo swelling e la dilatazione sono **isotropi**, senza strappi intergranulari!

*Ponte logico verso la Slide 6:* Ora accendiamo il reattore! Sotto flusso neutronico veloce e con un gradiente termico radiale di `~200 °C` dal centro caldo (`γ-BCC`) alla periferia più fredda (`α-U + δ-UZr₂`), la lega `U-10Zr` non resta statica: si riorganizza profondamente. Vediamo **cosa accade davvero *in-pile*** e leggiamolo direttamente sulle mappe SEM-EDS reali!

---

## SLIDE 6 — Evoluzione In-Pile del Combustibile: Swelling, FGR e Migrazione dello Zr (*In-Pile Fuel Evolution*)

**Takeaway chiave:** *~30% swelling vents 70–80% of fission gas while thermal gradients drive Zr migration.*  
**Fonti primarie verificate:** `NUREG/CR-7305` (Sec. 3–4) `[2]`, `PNNL-35642` `[3]`, `Yao et al. (2023)` (Fig. 10–13) `[10]`.

### 6.1 Analisi Discorsiva dei 4 Fenomeni Sequenziali (`01 → 04`)

I quattro step sul lato sinistro raccontano la **sequenza fisica concatenata** che trasforma uno slug metallico pieno e omogeneo in un combustibile irraggiato ristrutturato:

- **`01 • Radial Zr Redistribution` (Ridistribuzione Radiale dello Zirconio):**
  - **Perché accade?** Sotto irraggiamento, la potenza generata nel volume combustibile crea un ripido **gradiente termico radiale** (`~200 °C` dal centro caldo alla periferia più fredda, `[10]` p. 10). Nei pin solidi standard `U-10Zr`, il centro si trova nella fase monofasica **`γ-BCC`** (`> ~700–730 °C`), la fascia intermedia nella zona bifasica `β+γ` / `α+γ` (`~620–693 °C`) e il bordo esterno nella zona fredda `α+δ` (`< 617 °C`). Spinto dal gradiente di potenziale chimico tra le diverse fasi e dalla **termomigrazione (effetto Soret)**, **lo zirconio migra verso il centro caldo `γ`**, arricchendolo notevolmente di Zr (e al contempo innalzando il solidus proprio dove la temperatura è massima!), mentre lascia una **fascia intermedia impoverita di Zr** (arricchita di `U`) all'interno di un bordo esterno più freddo dove la diffusività è più lenta. *(Come vedremo nell'immagine a destra, in un pin anulare la geometria del gradiente termico genera addirittura una netta divisione in due anelli: cuore interno ricco in Zr e corona esterna impoverita in Zr!)*

- **`02 • Early Gas Swelling` (Rigonfiamento Precoce da Gas di Fissione):**
  - **Perché accade e perché NON distrugge la guaina?** La fissione dell'uranio produce circa il `~25%` di atomi di gas nobili insolubili (**xeno `Xe` e cripto `Kr`**). Nella matrice metallica relativamente plastica (soprattutto nelle zone `α-U` dove la crescita anisotropa nuclea cavità ai bordi di grano), questi gas precipitano rapidamente in bolle ad alta pressione, provocando un **rapido rigonfiamento volumetrico del `~30–33%`** già a bassissimo burnup (**`1–2 at%` BU**, `[2]` p. 31)!
  - **Richiamo perfetto alla Slide 3:** Poiché avevamo progettato la barra con **`75%` smeared density**, il volume libero del gap (`25%` dell'area interna) equivale esattamente al `33.3%` del volume dello slug! Quindi lo slug si espande liberamente fino a chiudere il gap **senza esercitare pressioni meccaniche distruttive sulla guaina** (evitando un eccessivo **FCMI** — *Fuel-Cladding Mechanical Interaction*).

- **`03 • Fission Gas Release (FGR)` (Rilascio dei Gas di Fissione):**
  - **Cosa succede non appena lo swelling raggiunge `~30–33%`?** Le bolle di gas sono diventate così grandi e ravvicinate da toccarsi e coalescere in una **rete continua di porosità aperta e interconnessa (*interconnected porosity*)** comunicante con la superficie dello slug e con il plenum superiore!
  - Di colpo, **`~70–80%` dei gas di fissione generati sfoga direttamente nel plenum** (`[2]` p. 31; ecco il motivo fisico del plenum da `1.4×` di Slide 3!). Una volta sgonfiate le bolle, lo swelling gassoso si arresta bruscamente: il combustibile è ormai una "spugna metallica" cedevole capace di deformarsi per creep sotto il debole contenimento della guaina, lasciando solo il lento rigonfiamento dei prodotti di fissione solidi (`~1–1.5%` vol. per `at%` BU) fino a burnup elevatissimi (`>15–20 at%`).

- **`04 • Na Infiltration (Baseline Pin)` — L'Arma a Doppio Taglio che Genera la Slide 7!**
  - Nel pin di riferimento **Na-bonded**, nel momento in cui la rete di pori si apre e si interconnette a `1–2 at%` BU, il **sodio liquido di bond** (spinto via dal gap che si chiude e attratto per capillarità) **infiltra i pori aperti del combustibile** (`[2]` p. 51).
  - **Effetto positivo (termico):** Prima dell'infiltrazione, i pori pieni di `Xe/Kr` (conducibilità termica bassissima, `~0.02 W/(m·K)`) abbattono la conducibilità effettiva `k_th` dello slug del `40–50%`. Quando il sodio liquido (`k_Na ≈ 60–70 W/(m·K)`) rimpiazza il gas dentro i pori, **recupera parzialmente la conducibilità termica** (`[2]` p. 51), mantenendo basse le temperature al centro!
  - **Effetto negativo (chimico — ponte diretto alla Slide 7!):** Come confermato da Mariani et al. e Yao et al. (`[10]` p. 11), sopra `500 °C` i **lantanidi prodotti di fissione (`La, Ce, Pr, Nd`)** presentano un'elevata solubilità nel sodio fuso (`T_m = 98 °C`) e nel cesio fuso prodotto di fissione (`T_m = 28 °C`). Il sodio infiltrato nei pori interconnessi crea dunque **canali di trasporto in fase liquida ad altissima velocità**, che dissolvono i lantanidi nella zona calda centrale e li trasportano lungo il gradiente termico fino alla periferia più fredda, dove precipitano direttamente contro la parete interna della guaina `HT9` scatenando l'**FCCI**!

### 6.2 Lettura Dettagliata della Figura SEM-EDS PIE — Tutti i 6 Pannelli `A–F` (*Yao et al., 2023, Fig. 11* `[10]`)

> **Nota di chiarezza metodologica fondamentale (da evidenziare con orgoglio all'esame!):**
> Questa figura PIE reale ad altissima risoluzione proviene da un **pin sperimentale anulare He-bonded** (senza sodio di bond, `55%` SD, irraggiato nel reattore **ATR** di INL per `132 giorni` fino a **`3.3% FIMA`** in guaina `HT9`, `[10]` pp. 9–11). Perché usarla in Slide 6? Perché è una delle caratterizzazioni SEM-EDS open-access più limpide e moderne in letteratura di **tutti i fenomeni chiave** della slide (swelling che chiude il vuoto, porosità interconnessa, ridistribuzione estrema U/Zr, tracciamento chimico di impurezze e migrazione del Nd), e inoltre anticipa visivamente la geometria **anulare He-bonded** della Lever 03 (Slide 9)!

Analizziamo cosa vediamo **concretamente** in ogni pannello e **quale fenomeno fisico** spiega ogni dettaglio:

- **Pannello A (`SEM sezione trasversale completa`, barra di scala `1 mm`):**
  - *Cosa vediamo:* L'intera sezione circolare del pin racchiusa nell'anello grigio scuro della guaina `HT9`. Al centro, il foro centrale inizialmente vuoto del combustibile anulare è quasi del tutto richiuso dallo **swelling verso l'interno (*inward swelling*)**, lasciando solo una piccola cavità nera irregolare al centro esatto. Soprattutto, balza agli occhi una **divisione netta in due anelli concentrici**: un **nucleo circolare interno grigio più compatto** (con pori piccoli e isolati) circondato da una **corona anulare esterna molto più spugnosa e traforata** da pori neri enormi e interconnessi! Il quadratino rosso segna la zona di confine tra i due anelli ingrandita nei pannelli B–F.
  - *Fenomeno fisico atteso e confermato (`[10]` p. 10):* Il nucleo interno, essendo più caldo e arricchito di Zr, si è trasformato nella fase **cubica `BCC UZr₂₊ₓ`** (con nano-domini $\omega$): essendo **isotropa**, trattiene pori fini, sferici e relativamente isolati. La corona esterna, impoverita di Zr e più fredda, è dominata dalla fase **`α-U` ortorombica** (con nano-precipitati di Zr): l'anisotropia della fase `α-U` e la bassa solubilità di Zr generano una porosità gassosa grossolana e fortemente interconnessa (conferma sperimentale diretta di quanto previsto in Slide 5!).

- **Pannello B (`SEM-BSE ingrandito sul confine`, barra di scala `200 µm`):**
  - *Cosa vediamo:* A **sinistra** si osserva il bordo della zona centrale ricca in Zr (grigio medio, pori piccoli); a **destra** la corona esterna ricca in U (matrice **bianca brillantissima** in elettroni retrodiffusi BSE perché l'uranio ha numero atomico $Z = 92$, molto maggiore di $Z_{\text{Zr}} = 40$, quindi appare più luminoso!) costellata di cavità nere giganti e interconnesse; al **centro** corre verticalmente una fascia scura serpeggiante/a zigzag che separa nettamente i due domini.

- **Pannelli C (`EDS U — Rosso`) e D (`EDS Zr — Verde`):**
  - *Cosa vediamo:* Sono esattamente **complementari**! Nel Pannello C (Uranio), la metà destra è rosso fuoco intensissimo (alta concentrazione di U), mentre la metà sinistra è rosso più cupo e il confine centrale è completamente nero (zero U). Nel Pannello D (Zirconio), la metà sinistra è verde acceso con grumi brillanti (zona interna ricca in Zr), mentre la metà destra è **quasi completamente nera** (corona esterna drasticamente impoverita di Zr!). In più, esattamente lungo la frattura serpeggiante centrale brilla un **filamento verde neon di Zr**.
  - *Fenomeno confermato:* Dimostrazione visiva diretta della **ridistribuzione radiale dello Zr** guidata dal gradiente termico (Step `01`).

- **Pannello E (`EDS Si — Blu`):**
  - *Cosa vediamo:* Lo sfondo è quasi ovunque nero, eccetto un **nastro blu elettrico a zigzag** che si sovrappone con precisione millimetrica al filamento verde di Zr del Pannello D!
  - *Fenomeno fisico spiegato:* Si tratta di composti **`ZrSiₓ`** (`[10]` p. 11) dovuti alla co-segregazione dello zirconio con tracce di **silicio (`Si`)** provenienti con tutta probabilità dagli **stampi in quarzo (`SiO₂`)** utilizzati durante l'*injection casting* (Slide 4, Step 1B)! Questo dimostra quanto la purezza di fabbricazione (Slide 4) lasci un'impronta chimica indelebile nella microstruttura irraggiata.

- **Pannello F (`EDS Nd — Magenta`):**
  - *Cosa vediamo:* Il **neodimio (`Nd`)** — scelto come tracciante rappresentativo dei lantanidi prodotti di fissione (`La, Ce, Pr, Nd`) — appare come puntini e grumi magenta concentrati nella metà sinistra (zona centrale ricca in Zr) con un **netto accumulo subito a ridosso del confine a zigzag**, mentre nella corona destra il segnale è molto più scarso (benché presente nei pori interconnessi).
  - *Fenomeno fisico e domanda scientifica aperta (`[10]` p. 11):* Anche in **assenza totale di sodio di bond**, il neodimio ha chiaramente iniziato a migrare radialmente seguendo il gradiente termico verso l'esterno (accumulandosi contro la barriera microstrutturale `ZrSiₓ / UZr₂`)! Poiché senza sodio l'unico metallo alcalino liquido disponibile come solvente dei lantanidi è il **cesio di fissione (`Cs`)** — che a `8%` BU ammonta a soli `0.65 g` per `100 g` di combustibile (`[10]` p. 11) — il meccanismo esatto di trasporto dei lantanidi nei pin He-bonded (*Cs-assisted vs trasporto in fase vapore/superficiale nei pori*) resta un tema attivo di ricerca (il che giustifica l'uso di dopanti e barriere anche nello Stage 2!).

*Ponte logico verso la Slide 7:* Nel pin baseline **Na-bonded**, il sodio infiltrato nei pori (Step 04) rende questo trasporto dei lantanidi estremamente rapido ed efficiente fino alla guaina `HT9`. Vediamo quindi nella Slide 7 **cosa succede quando i lantanidi e l'uranio reagiscono chimicamente con l'acciaio `HT9`!**

---

## SLIDE 7 — Interazione Chimica Combustibile-Guaina (FCCI) ed Eutettico U–Fe (*FCCI & Eutectic*)

**Takeaway chiave:** *Lanthanide FCCI thins HT9 at steady state; U–Fe eutectic (~725 °C) limits transients.*  
**Fonti primarie verificate:** `NUREG/CR-7305` `[2]`, `PNNL-35642` `[3]`, `Miao et al. (2021) ANL/CFCT-21/19` (Fig. 2-1) `[5]`, `Carmack et al. (2016)` `[12]`, `Wang et al. (2022)` `[13]`, `Harp et al. (2017)` `[Extra-13]`, `Paaren et al. (2022)` `[Extra-12]`.

### 7.1 Analisi Discorsiva della Catena di Degradazione a 3 Stadi (Sinistra)

La Slide 7 distingue nettamente due regimi fisici che governano il cedimento chimico della guaina: la **corrosione allo stato solido/liquido-mediata in esercizio stazionario** (Step `01` e `02`, che fissa il tetto `PICT ≤ 650 °C`) e la **fusione eutettica rapida in transitorio incidentale** (Step `03`, soglia `~725 °C`).

- **`01 • Transport Driver — Lanthanide Attack`:**
  - I lantanidi prodotti di fissione — principalmente **neodimio (`Nd`), cerio (`Ce`), lantanio (`La`) e praseodimio (`Pr`)**, che insieme rappresentano una frazione rilevante della resa di fissione e sono praticamente insolubili nella lega `U–Zr` — migrano lungo il gradiente termico (veicolati dal sodio/cesio liquido nei pori interconnessi, Slide 6) fino alla superficie interna (ID) della guaina `HT9`.
  - Giunti a contatto con l'acciaio ferritico-martensitico, i lantanidi reagiscono chimicamente con il ferro (`Fe`) formando una serie di **composti intermetallici `Ln–Fe` duri e fragilissimi** (es. `Fe₁₇Ln₂`, `Fe₂Ln`), mentre il ferro diffonde in senso opposto verso il combustibile (`[12]`, `[13]`, `[Extra-13]`).

- **`02 • Structural Degradation — Cladding Wastage`:**
  - Il danno non è un semplice "arrugginimento" superficiale: è un vero **assottigliamento strutturale (*wastage*)** della parete portante della guaina, prodotto da tre processi sinergici:
    1. **Impoverimento di ferro (*Fe depletion*) e ingresso di lantanidi (`Ln ingress`)** — che, come dimostrato dalla mappatura SEM-EDS ad alta risoluzione di Harp et al. (`[Extra-13]` su FFTF `MFF3` a `615 °C`), penetrano preferenzialmente anche **lungo i bordi di grano dell'HT9** (spesso prima ancora di essere visibili al microscopio ottico!);
    2. **Precipitazione della fase intermetallica fragile `σ-FeCr`:** Poiché i lantanidi consumano preferenzialmente il ferro (`Fe`) della lega `Fe-12Cr`, la matrice residua si arricchisce localmente di cromo (`Cr`) fino a spingere la composizione nel campo di stabilità della **fase sigma (`σ-FeCr`)**, un composto tetragonale noto in metallurgia per essere estremamente duro e fragilissimo! I test micromeccanici su micro-cantilever condotti da Wang et al. (`[13]`) sulla zona FCCI dell'HT9 irraggiato a `650 °C` confermano un drastico indurimento e una frattura completamente fragile dovuta proprio agli intermetallici `Ln–Fe` e alla fase `σ-FeCr`;
    3. **Decarburazione interna (`FCCI CD`):** Il carbonio dell'HT9 diffonde verso il combustibile (uranio e zirconio sono fortissimi formatori di carburi `UC / ZrC`), sciogliendo i carburi rinforzanti `M₂₃C₆` della martensite rinvenuta e trasformando lo strato in ferrite molle e priva di resistenza a creep.
  - **Conseguenza meccanica e limite empirico (`660 °C → 650 °C PICT cap`):** Lo strato degradato (fragile o decarburato) **non porta più carico meccanico**. Se lo spessore iniziale della guaina è $t_0$ e il wastage totale è $d_{\text{FCCI}} + d_{\text{CCCI}}$, lo spessore resistente effettivo si riduce a $t_{\text{eff}} = t_0 - d_{\text{FCCI}} - d_{\text{CCCI}}$. Poiché la tensione circonferenziale (*hoop stress*) indotta dai gas di fissione nel plenum è inversamente proporzionale allo spessore:
    $$\sigma_\theta = \frac{P \cdot r}{t_{\text{eff}}}$$
    e la velocità di creep termico dell'HT9 segue una legge di potenza $\dot{\varepsilon} \propto \sigma_\theta^n \exp(-Q/RT)$ con esponente $n \approx 5\text{–}8$, **perdere anche solo il 25–30% dello spessore porta a moltiplicare di 4–10 volte la velocità di creep!** È esattamente ciò che avvenne nell'esperimento **EBR-II `X447`**, dove i due pin gemelli **`DP70` e `DP75`** (a `~10 at%` BU e **`660 °C`** PICT, con zone FCCI spesse `70–170 µm` su una parete di soli `381 µm`, `[2]` p. 41) **si ruppero per creep accelerato da wastage**! Questo singolo confine sperimentale fissa rigorosamente il **limite stazionario `PICT ≤ 650 °C`** in `NUREG/CR-7305` `[2]`.

- **`03 • Transient Breach — Eutectic Liquefaction (~725 °C)`:**
  - Durante un transitorio incidentale di sovrapotenza (*TOP*, *Transient Overpower*) o sottoraffreddamento (*LOF*, *Loss of Flow*), se la temperatura all'interfaccia combustibile-guaina supera **`~725 °C`**, si attiva un meccanismo completamente diverso e catastrofico: la **liquefazione eutettica**.
  - **Termodinamica esatta del sistema binario `U–Fe`:** Nonostante l'uranio puro fonda a `1135 °C` e il ferro puro a `1538 °C`, nel diagramma di stato binario `U–Fe` esiste una profonda reazione eutettica a **`~725 °C`** (composizione `~66 at% U / ~34 at% Fe`):
    $$L \rightleftarrows \text{U}_6\text{Fe} + \text{UFe}_2$$
    dove **`U₆Fe`** (fase ricca in uranio, `~85.7 at% U`) e **`UFe₂`** (fase di Laves cubica C15 ricca in ferro, `~66.7 at% Fe`) si formano per interdiffusione allo stato solido nella sequenza `U → U₆Fe → UFe₂ → Fe` (`[2]` p. 39). Appena $T \ge 725\ ^\circ\text{C}$, l'interfaccia **fonde istantaneamente** generando una fase liquida che erode la parete dell'HT9 a velocità di ordini di grandezza superiori alla diffusione allo stato solido (micron al secondo/minuto anziché micron all'anno!), portando a rottura rapida della guaina e rilocazione del combustibile!
  - *(Nota Q&A di altissimo livello: perché `~725 °C` è il riferimento per `U–Fe`, ma alcuni lantanidi abbassano ulteriormente la soglia? Come documentato da Xie et al. `[15]` p. 11 e `NUREG/CR-7305` `[2]` p. 39, sistemi `Ce–Fe` o `Ln–Ni` presentano eutettici locali anche più bassi, fino a `~590–650 °C` se presenti in alte concentrazioni, il che rafforza ulteriormente la necessità di mantenere `PICT ≤ 650 °C` in stazionario e di evitare acciai ricchi di Ni come il `316SS`!)*

### 7.2 Lettura Dettagliata della Metallografia Ottica — *EBR-II X447/A Pin DP04* (*Miao et al., 2021, Fig. 2-1* `[5]`)

#### Cosa vediamo concretamente nella metallografia (da sinistra a destra, barra di scala `100 µm`)
Questa celebre micrografia ottica di sezione trasversale (dopo attacco chimico metallografico) mostra l'intero spessore della parete della guaina `HT9` (~`381 µm` nominali nel pin `DP04`, fratello non rotto di `DP70/DP75` nell'assemblaggio caldo `X447/A`, `[5]` p. 14), affiancata dal combustibile a destra:

1. **`CCCI CD` (estrema sinistra, banda bianca sottile `~15–20 µm`):** È il lato esterno a contatto con il sodio refrigerante primario che scorre nel nocciolo (**CCCI** = *Coolant-Side Cladding Chemical Interaction*; **CD** = *Carbon Depletion*). **Perché appare BIANCA brillante?** Nell'attacco metallografico acido, i carburi fini `M₂₃C₆` della martensite rinvenuta scuriscono la superficie creando contrasto puntinato scuro; qui il sodio caldo ha estratto il carbonio (*decarburazione*) dissolvendo i carburi, per cui la ferrite decarburata residua non si attacca e **riflette la luce apparendo bianca**!
2. **`Unaffected HT9` (fascia centrale più ampia, grigio puntinato scuro):** È il cuore intatto della guaina, formato da **martensite rinvenuta** con la sua densa rete di carburi `M₂₃C₆` e listelli intatti. È l'**unica frazione di spessore** che sostiene effettivamente lo sforzo circonferenziale (*hoop stress*) dei gas di fissione.
3. **`FCCI CD` (banda bianca ampia a destra del centro, `~50–70 µm`, con venature scure lungo i bordi di grano):** È lo strato di **decarburazione lato combustibile (*Fuel-Side Carbon Depletion*)**, che avanza *davanti* al fronte dei lantanidi! Anche qui la perdita di carbonio (migrato nel combustibile) distrugge la martensite rinvenuta lasciando una fascia bianca di ferrite debole con bordi di grano marcati.
4. **`FCCI FP` (strato sottile scuro, poroso e fratturato sul bordo interno della guaina, `~20–40 µm`):** È lo strato di **interazione con i prodotti di fissione (*Fission Product Layer*)**, dove i lantanidi (`Nd, Ce, La, Pr`) hanno reagito direttamente con il ferro formando intermetallici fragili `Ln–Fe` e fase `σ-FeCr`.
5. **Gap/interfaccia scura e `U-10Zr Fuel` (estrema destra):** La matrice scura e porosa del combustibile metallico irraggiato.

#### Quale fenomeno ci aspettavamo di vedere e cosa ci insegna
Osservando la barra di scala da `100 µm` si constata visivamente, senza bisogno di equazioni, che **oltre un quarto dell'intero spessore della parete metallica di `DP04` è già stato compromesso** dalla somma `CCCI CD + FCCI CD + FCCI FP`! Ed è proprio l'inclusione di questo spessore perso nel codice **BISON** (via fattore di degrado $F_{\text{degr}}(r)$, Appendice A) a spiegare quantitativamente il picco di deformazione del `1.5–2%` di `DP04/DP11` e la rottura di `DP70/DP75` a `660 °C`.

*Ponte logico verso la Slide 8:* Finora abbiamo parlato di `HT9` come della nostra guaina di riferimento e abbiamo appena scoperto il suo tallone d'Achille chimico-termico sopra `600–650 °C`. Ma **perché abbiamo scelto `HT9` (acciaio BCC ferritico-martensitico) al posto dei classici acciai inossidabili austenitici `FCC` (`316SS`, `D9`, `15-15Ti`) che hanno una resistenza al creep iniziale migliore e non hanno transizione duttile-fragile?** La risposta definitiva, legata alla dose estrema di `100–200 dpa`, è nella Slide 8!

---
## SLIDE 8 — Metallurgia della Guaina: Acciai Austenitici FCC vs Ferritico-Martensitici BCC (HT9)

**Takeaway chiave:** *BCC HT9 limits swelling (<2% at 200 dpa), trading off DBTT shift and >650 °C creep.*  
**Fonti primarie verificate:** `NUREG/CR-7305` `[2]`, `Klueh (2004) ORNL/TM-2004/176` (Fig. 4) `[6]`, `Klueh (2018) Phil. Mag.` `[6]`, `Sencer et al. (2009)` `[14]`.

### 8.1 Confronto Testa a Testa (*Head-to-Head*) — Le 4 Righe e i Due Verdetti Finali

La griglia `2×6` a sinistra contrappone direttamente le due grandi famiglie di acciai strutturali per SFR — **Austenitici FCC (`316SS / D9`)** a sinistra contro **Ferritico-Martensitici BCC (`HT9` baseline)** a destra — lungo quattro criteri decisivi, con codifica cromatica "a semaforo" (`rosso = deal-breaker`, `ambra = compromesso/rischio`, `verde = vantaggio`):

#### Riga `01 • Microstructure & Chemistry`
- **FCC (`316SS / Ti-modified D9`):** Matrice austenitica **cubica a facce centrate (FCC)** stabilizzata da un **alto tenore di nichel (`~10–15 wt% Ni`)** (oltre a `~15–17 wt% Cr`, `~2% Mo`, e nel `D9` / europeo `15-15Ti` una piccola aggiunta di `~0.25–0.4% Ti` per precipitare `TiC` fini), tipicamente lavorata a freddo (`20% CW` — *Cold-Worked*) per introdurre dislocazioni che ritardino lo swelling.
- **BCC (`HT9` Baseline):** Matrice **cubica a corpo centrato (BCC)** a struttura di **martensite rinvenuta** (*tempered martensite*, ottenuta con `1050 °C` / `750 °C` di Slide 4), con composizione nominale **`Fe–12Cr–1Mo–0.5W–0.5Ni–0.3V–0.2C`** (notare il bassissimo nichel, `0.5 wt%`, e l'alto cromo, `12 wt%`, con `Mo/W` per rinforzo in soluzione solida e `V/C` per carburi `M₂₃C₆` e `MX`).

#### Riga `02 • Void Swelling (@ 200 dpa)` — **IL CRITERIO DECISIVO (`DEAL-BREAKER` vs `ADVANTAGE`)**
- **Perché nasce il *void swelling* sotto neutroni veloci?** Ogni neutrone veloce strappa atomi dal reticolo creando coppie uguali di **vacanze** (*vacancies*) e **atomi auto-interstiziali** (*Self-Interstitial Atoms*, SIAs). Se tutte le vacanze e gli interstiziali si ricombinassero tra loro, non ci sarebbe rigonfiamento. Tuttavia, i campi elastici di deformazione delle **dislocazioni** attraggono preferenzialmente gli interstiziali (che causano una dilatazione elastica locale maggiore) rispetto alle vacanze: questa asimmetria si chiama **bias dislocazionale (*dislocation bias*)**. L'assorbimento preferenziale di interstiziali lascia nel cristallo una **sovrassaturazione netta di vacanze**, che (stabilizzate da tracce di elio da trasmutazione `(n,α)`, `[6]` Klueh 2018 p. 8) si aggregano formando **cavità tridimensionali (*voids*)**, facendo letteralmente gonfiare il metallo di volume ($\Delta V/V_0$)!
- **FCC (`DEAL-BREAKER`):** Gli acciai austenitici FCC possiedono un **elevato bias dislocazionale** (per il maggior volume di rilassamento elastico degli interstiziali nel reticolo compatto FCC) e pochi *sink* neutri di ricombinazione. Dopo un periodo di incubazione (`~45 dpa` per `20% CW 316SS`, esteso a `~90 dpa` nei `CW D9 / 15-15Ti` grazie ai nanoprecipitati `TiC` che intrappolano temporaneamente i difetti), **tutti gli acciai austenitici entrano inevitabilmente in un regime universale di rigonfiamento catastrofico (*breakaway swelling*) a velocità di `~1%/dpa`** (Legge di Garner, `[6]` Klueh 2018 p. 3)! Un rigonfiamento del `10–30%` deforma le barre e le scatole esagonali fino a chiudere i canali del sodio e bloccare lo scarico del combustibile, imponendo il verdetto **`FCC CAP: ~10 at% BU (Runaway Void Swelling)`**.
- **BCC `HT9` (`ADVANTAGE`):** L'acciaio ferritico-martensitico `HT9` combina **due difese fisiche fondamentali**: (1) un **basso bias dislocazionale intrinseco** della struttura BCC (anche leghe binarie pure BCC Fe–Cr senza precipitati non superano `~0.2%/dpa`, `[6]` Klueh 2018 p. 3); (2) una **densità straordinaria di *sink* neutri** (bordi dei listelli martensitici sub-micrometrici, bordi di grano ex-austenitici e interfacce dei carburi `M₂₃C₆`), dove vacanze e interstiziali si incontrano e si **annichiliscono per ricombinazione** prima di poter nucleare vuoti! Risultato sperimentale: **`< 2%` di void swelling fino a `200 dpa` a `400–450 °C`**, abilitando burnup fino a `14–20 at%`!

#### Riga `03 • Low-T Embrittlement (< 400 °C)` — **IL PRIMO COMPROMESSO DELL'HT9 (`ADVANTAGE` vs `TRADE-OFF`)**
- **FCC (`ADVANTAGE`):** Gli acciai FCC possiedono 12 sistemi di scorrimento compatti `{111}<110>` con una barriera di attrito reticolare (**sforzo di Peierls–Nabarro**) bassissima e quasi indipendente dalla temperatura: quindi il limite di snervamento $\sigma_y$ rimane sempre inferiore allo sforzo di rottura per clivaggio anche a temperature criogeniche → **nessuna transizione duttile-fragile (nessun shift di DBTT)**.
- **BCC `HT9` (`TRADE-OFF`):** Nei metalli BCC, al contrario, il nucleo non planare delle dislocazioni a vite genera un alto sforzo di Peierls fortemente crescente al calare della temperatura, producendo intrinsecamente una **Temperatura di Transizione Duttile-Fragile (DBTT)**. Sotto irraggiamento a basse temperature (**`< 400 °C`, ossia $< 0.4\,T_m$**), dove i difetti puntuali sono poco mobili e non riescono a ricuocersi termicamente, l'HT9 subisce un forte **indurimento da irraggiamento ($\Delta \sigma_y$)** causato da due meccanismi congiunti (`[6]` Klueh 2004 p. 16):
  1. **Accumulo di *dislocation loops*** (anelli di dislocazione interstiziali e cluster di difetti);
  2. **Precipitazione della fase `α′` ricca di cromo (*Cr-rich α′*):** Nel diagramma di fase `Fe–Cr` esiste una lacuna di miscibilità sotto `~475 °C` ("infragilimento a 475 °C"). Quando il tenore di cromo supera **`~9 wt% Cr`** (e l'HT9 contiene **`12 wt% Cr`**!), l'irraggiamento accelera la diffusione facendo precipitare nanodomini coerenti e fragilissimi di fase `α′` ricca in Cr (`[14]` p. 4). *(Attenzione al collegamento diretto con la Slide 9: ecco perché la lega avanzata ODS viene formulata a **`9Cr`** e non `12Cr`, per abbattere drasticamente il rischio di `α′`!)*
  - Innalzando $\sigma_y$, la temperatura a cui $\sigma_y(T)$ incrocia lo sforzo di clivaggio $\sigma_f$ (criterio di Cottrell–Petch) si sposta drasticamente verso destra: **`ΔDBTT ≈ +155 °C`** (portando la DBTT da `~−35 °C` fino a **`~+120 °C`**). **Perché è un compromesso gestibile e non un deal-breaker?** Per due motivi decisivi: (a) **satura completamente già a `10–17 dpa`** (non peggiora andando a 200 dpa!); (b) **`+120 °C` rimane molto al di sotto dei `~400 °C`** del nocciolo SFR in esercizio normale! La guaina è quindi perfettamente duttile in reattore; richiede solo procedure controllate di manipolazione/ricarica e avviamento sopra ~150 °C (o bassi sforzi a freddo) durante gli arresti (*cold shutdown / refueling*).

#### Riga `04 • High-T Creep & FCCI (> 600 °C)` — **IL SECONDO COMPROMESSO (`Ni-FCCI RISK` vs `650 °C CAP`)**
- **FCC (`Ni-FCCI RISK`):** Gli austenitici FCC hanno un coefficiente di autodiffusione più lento dei BCC e dunque una resistenza al creep termico iniziale superiore sopra 600 °C. Tuttavia, il loro **alto contenuto di nichel (`10–15 wt% Ni`) è un disastro chimico con il combustibile metallico**: il Ni diffonde rapidamente, viene lisciviato dal sodio caldo (*Ni leaching*) e forma con l'uranio e i lantanidi composti ed **eutettici a temperatura ancora più bassa di quelli del ferro** (es. `Pr–Ni` fonde già a `822 K = 549 °C`, `[15]` p. 19!), accelerando violentemente l'FCCI!
- **BCC `HT9` (`650 °C CAP`):** La resistenza al creep dell'HT9 a `550–600 °C` (~`60 MPa` per rottura a `10⁵ h` a `600 °C`, `[6]` Klueh 2004) poggia interamente sulla stabilità della sua **sottostruttura a listelli martensitici** bloccata dai carburi `M₂₃C₆`. **Sopra `600–650 °C`**, l'alta diffusività nel reticolo aperto BCC innesca due fenomeni di ammorbidimento termico irreversibile:
  1. **Ingrossamento per maturazione di Ostwald (*coarsening*) dei carburi `M₂₃C₆`** (che perdono la capacità di bloccare le dislocazioni, mentre precipita fase di Laves `Fe₂(Mo,W)` impoverendo la matrice di W e Mo);
  2. **Rinvenimento dinamico / *lath recovery*** (i listelli martensitici stretti si riorganizzano in subgrani equiassici molli a bassa densità di dislocazioni).
  - Ne consegue un **crollo rapido della resistenza a creep sopra `650 °C`**, esattamente dove esplode anche il *wastage* FCCI visto in Slide 7!

- **Verdetti allineati in fondo:** **`FCC CAP: ~10 at% BU (Runaway Void Swelling)`** vs **`HT9 WINDOW: 400–650 °C (< 2% Swelling to 200 dpa)`**.

### 8.2 Lettura Dettagliata dei Due Grafici sulla Destra

#### Grafico Superiore — *Void Swelling vs Dose (`400–450 °C`, `0–200 dpa`)* (`[6]` Klueh 2018, `[14]` Sencer 2009, `[2]` NUREG/CR-7305)
- *Cosa vediamo concretamente:* Sull'asse orizzontale la **Fast Neutron Displacement Dose (`0–200 dpa`)**, sull'asse verticale il **Volumetric Void Swelling $\Delta V/V_0$ (`0–30%`)**, con una linea verde tratteggiata orizzontale di riferimento al **`2% Swelling Reference`**:
  - **Curva Rossa solida (`20% CW 316SS`, FCC):** Resta piatta sotto l'1% fino a **`~45 dpa`** (periodo di incubazione), poi svolta bruscamente verso l'alto con pendenza quasi verticale di **`~1%/dpa`**, superando il `30%` di rigonfiamento già attorno a `~75 dpa`!
  - **Curva Ambra tratteggiata (`CW D9 / 15-15Ti`, FCC):** Mostra il beneficio della modifica al titanio (`TiC`), che raddoppia l'incubazione spostandola fino a **`~90 dpa`**, ma subito dopo decolla con la **stessa identica pendenza universale `~1%/dpa`** (superando il `25–30%` prima dei `120 dpa`!).
  - **Curva Verde in basso con fascia ombreggiata (`HT9 12Cr BCC & 9–12Cr F/M`):** Resta schiacciata rasoterra **al di sotto della linea del `2%`** per l'intero intervallo `0–200 dpa`! La linea solida rappresenta la media massiva (*bulk average*), la fascia verde chiara rappresenta il limite superiore locale / variabilità tra colate (*local / heat upper bound*), ancorata a quattro punti sperimentali reali:
    - **Phénix (`115–142 dpa`):** `≤ 0.5%`;
    - **FFTF duct (`155 dpa` a `443 °C`, Sencer et al. 2009 `[14]` p. 4):** media bulk **`0.3%`** (con cavità di diametro medio `~28 nm` e densità `2.5 × 10²⁰ m⁻³`), picco isolato locale **`1.2%`**;
    - **FFTF (`200–208 dpa` a `400 °C`, Klueh 2018 `[6]` p. 7 e Sencer `[14]` p. 5):** media **`~0.3–0.9%`** (`~1%` senza sforzo a `208 dpa`, `< 2%` max in condizioni nominali).
- *Fenomeno atteso e significato ingegneristico:* La forbice tra le curve FCC (che schizzano fuori scala a `75–120 dpa`) e l'HT9 (che resta `< 2%` a `200 dpa`) dimostra visivamente in un colpo d'occhio perché **nessun acciaio austenitico può reggere i `100–200 dpa` del mandato Aurora (Slide 2)**.

#### Grafico Inferiore — *Charpy ΔDBTT Shift* (*Klueh, ORNL/TM-2004/176, Fig. 4* `[6]`)
- *Cosa vediamo concretamente:* Curve di resilienza **Charpy V-notch** per acciaio **Sandvik HT9 (`12Cr-1MoVW`)**: asse orizzontale **`TEMPERATURE (°C)` da `−200` a `+300 °C`**, asse verticale **`ENERGY (J)` da `0` a `40 J`**.
  - **Domanda classica d'esame ("Perché l'energia Charpy massima è solo ~21 J invece dei 150–200 J di un acciaio da costruzione?"):** Come verificato direttamente su `ORNL/TM-2004/176` p. 8 `[6]`, i provini irraggiati nelle capsule compatte del reattore FFTF sono **provini Charpy miniaturizzati a mezza scala (*half-size specimens*)**, che assorbono un'energia assoluta molto più piccola dei provini standard ASTM E23 (`10×10×55 mm`), pur riproducendo fedelmente la forma a S e lo spostamento relativo $\Delta\text{DBTT}$!
  - **Curva a cerchi pieni (`● NORMALIZED AND TEMPERED`, non irraggiato):** Classica sigmoide duttile-fragile con *Lower Shelf* a `~1 J` sotto `−100 °C`, punto di flesso (DBTT) attorno a **`~−20 / −35 °C`** e *Upper Shelf Energy* (**USE**) pari a **`~21 J`** già sopra `+50 °C`.
  - **Curve a quadrati (`■ 10 dpa, 365 °C, FFTF`) e rombi (`◆ 17 dpa, 365 °C, FFTF`):** Due effetti drammatici e immediatamente visibili:
    1. L'intera curva a S si sposta verso destra di **`ΔDBTT ≈ +155 °C`**, posizionando la transizione attorno a **`~+120–130 °C`** (comunque ben sotto i `400 °C` di ingresso nocciolo!);
    2. L'**Upper Shelf Energy (USE) si dimezza**, calando da `~21 J` a **`~10–11 J`** (riduzione della tenacità duttile residua per lo strappo micro-duttile facilitato dall'indurimento della matrice).
    3. **Sovrapposizione quasi perfetta tra `10 dpa` (`■`) e `17 dpa` (`◆`):** È la prova sperimentale visiva della **saturazione dell'infragilimento già entro `10–17 dpa`**! Anche irraggiando ulteriormente a `365 °C`, la densità di *loops* e precipitati raggiunge un equilibrio dinamico senza peggiorare indefinitamente.

*Ponte logico verso la Slide 9:* La diagnosi dei limiti del nostro sistema baseline `U-10Zr (Na) / HT9` è ora **completa e matematicamente chiusa**. Abbiamo esattamente **tre barriere da superare** per la prossima generazione di combustibile: (1) l'**FCCI** da lantanidi e l'eutettico `725 °C`; (2) il **rifiuto piroforico del sodio di bond (RCRA)** a fine vita; (3) il **tetto di creep dell'HT9 a `650 °C`**. Nella Slide 9 presentiamo le **4 leve tecnologiche** progettate per risolvere ciascuno di questi tre problemi alla radice!

---

## SLIDE 9 — Leve Avanzate di Mitigazione (*Advanced Mitigation Levers*)

**Takeaway chiave:** *Four levers address FCCI wastage, sodium-bond waste, and the 650 °C HT9 creep cap.*  
**Fonti primarie verificate:** `Xie et al. (2018)` `[15]`, `Yao et al. (2023)` `[10]`, `Seki et al. (2004)` `[16]`, `IAEA-TECDOC-1689` `[7]`, più i 9 PDF di backup mirati `[Extra-03]`–`[Extra-11]` e `[Extra-13]`.

La slide è organizzata in una matrice simmetrica `2×2`: la **riga superiore** (Leve `01` e `02`, blu) attacca il problema dell'**FCCI** agendo sull'interfaccia e sulla chimica del combustibile (anche mantenendo la guaina `HT9`); la **riga inferiore** (Leve `03` e `04`, verdi) trasforma l'architettura della barra e la guaina stessa per eliminare il **sodio RCRA** e superare il **tetto dei `650 °C`**.

### 9.1 `LEVER 01` (*Interface Barrier*) — *Internal Anti-FCCI Barriers*
- **Concetto e lettura dello schema vettoriale:** Lo schema mostra tre strati contigui e saldamente aderenti: a sinistra il combustibile **`U–10Zr`** (blu chiaro) con il flusso rosso-arancio di **`Ln, U`** che cerca di diffondere verso destra; a destra la parete di **`HT9 Cladding Wall (600 µm)`** con il flusso grigio di **`Fe, Cr`** che cerca di diffondere verso sinistra; in mezzo un muro fisico continuo **`Zr / Cr / TiN ID Barrier`** (`20–100 µm` liner/CVD, oppure rivestimento ceramico sub-µm via ALD), con due interfacce di blocco tratteggiate che impediscono sia il *wastage* `Ln–Fe` sia la formazione dell'eutettico **`U–Fe` a `725 °C`**.
- **Confronto reale tra le tecnologie di barriera (verificato da `[Extra-03]`–`[Extra-08]`):**
  - **Liner metallico co-estruso in `Zr` (`~50–100 µm`) o foglio di `V`:** Nelle prove in coppie di diffusione a `800 °C` (`[Extra-03]`, `[Extra-07]`), lo **Zr-liner blocca completamente l'interdiffusione `Ln–Fe` e `U–Fe`**, formando all'interfaccia uno strato intermetallico stabile `Zr(Fe,Cr)₂`. *Tuttavia*, lo studio comparativo di Oh et al. (2024 `[Extra-07]`) dimostra un trade-off meccanico reale: la co-estrusione/laminazione meccanica del liner in Zr altera sensibilmente le proprietà meccaniche e la texture del tubo HT9 e rischia di lasciare zone non perfettamente aderenti (*unbonded regions*).
  - **Rivestimento in `Cr` elettrodeposto (`≥ 20 µm`) o `CVD`:** Come dimostrato dal gruppo KAERI (Yeo et al. `[Extra-04]`, `[Extra-05]`, `[Extra-06]` e Oh `[Extra-07]`), il Cr elettrodeposto su ID di HT9 **preserva intatte le proprietà meccaniche dell'HT9 nudo** e ha ottima adesione fino al 30% di deformazione a scoppio (*burst*); le microcricche indotte dall'idrogeno nella deposizione in corrente continua (DC) vengono eliminate tramite **elettrodeposizione a corrente pulsata (PC, spessore > 20 µm, microstruttura bimodale `[Extra-05]`)** e soprattutto tramite **nitrurazione al plasma RF a `600 °C` (`[Extra-06]`)**, che chiude le microcricche e crea uno strato ceramico superficiale **`CrN / Cr₂N`** di `~0.75–1 µm`! Inoltre il Cr su HT9 è già stato testato *in-pile* fino a **`8.7 at%` BU** nell'esperimento INL **ATR `AFC-4C-R5`** (`[Extra-08]`, Capriotti 2020) con deformazione diametrale contenuta allo `0.6–0.8%`.

### 9.2 `LEVER 02` (*Matrix Chemistry*) — *Fuel Dopants (`Pd, Sn, Sb`)*
- **Concetto e lettura dello schema vettoriale:** Anziché limitarsi a fermare i lantanidi quando arrivano alla guaina, questa leva **li "incatena" chimicamente direttamente dentro la matrice `U–10Zr`** prima ancora che possano migrare! Lo schema illustra la matrice `U–10Zr` a sinistra con tre "trappole intermetalliche stabili" che legano chimicamente gli atomi mobili di `Nd`, `Ce`, `Ln` (pallini arancioni) trasformandoli in composti stabili e alto-fondenti — **`PdLn / Pd₄Ln₃`**, **`Sn–Ln`** (`Ln₅Sn₃`) e **`Ln₄Sb₃`** — così che la guaina `HT9` a destra veda un **flusso di lantanidi soppresso (*Suppressed Ln Flux — FCCI Curtailed*)**.
- **Perché funziona termodinamicamente e quali sono i compromessi reali (`[15]`, `[Extra-09]`–`[Extra-11]`, `[Extra-13]`):**
  - **Principio termodinamico (`[Extra-09]` Mariani 2011):** Un dopante efficace deve formare con i lantanidi composti aventi energia libera di formazione $\Delta G_f$ molto più negativa (più stabili) rispetto ai composti `Ln–Fe` della guaina e con punto di fusione elevato (evitando fasi liquide a `600–700 °C`).
  - **Palladio (`Pd`, `1–4 wt%` scalato al burnup):** Nelle coppie di diffusione a `580–700 °C` contro Fe puro (`[Extra-10]` Egeland 2013), `Nd/Ce/Pr` puri formano fasi fuse che divorano il Fe, mentre l'aggiunta di Pd in rapporto 1:1 sopprime drasticamente la reazione! Ancora più straordinario: in `FFTF MFF3` (`[Extra-13]` Harp 2017), l'analisi SEM-EDS ha scoperto **precipitati naturali di Pd di fissione + lantanidi** (`18% Pd, 11% La, 10% Ce, 32% Nd, 6% Sm`) proprio nel centro del combustibile — prova *in-pile* diretta che il meccanismo funziona davvero! *Attenzione ai limiti del Pd:* è un metallo prezioso costosissimo (a meno di **riciclarlo dall'electrorefining di EBR-II**, Proposta 02 di Slide 11!), e se in eccesso lega anche Zr (`Zr/Pd = 2`) o U (`UPd₄`).
  - **Stagno (`Sn`) e Antimonio (`Sb`):** Lo stagno (`U-10Zr-4.3Sn`, Benson et al. 2017 `[Extra-11]`) è abbondante ed economico, forma precipitati **`Ln₅Sn₃`**, ha un rapporto **`Zr/Sn < 2`** (impoverisce meno la matrice di Zr rispetto a Pd e rilascia addirittura lo Zr legato inizialmente in `Zr₅Sn₃` man mano che si producono lantanidi in reattore!), con minimo impatto su solidus e liquidus. L'antimonio (`Sb`, Xie 2018 `[15]`) forma **`Ln₄Sb₃`** e innalza i solidus dei sistemi ternari (`Ce–Fe–Sb` non fonde neppure a `973 K = 700 °C`, contro fusione a `865 K` del binario `Ce–Fe`!).

### 9.3 `LEVER 03` (*Pin Geometry*) — *Annular He-Bonded (`55%` Smeared Density)*
- **Perché nasce questa leva? Il problema normativo e ambientale RCRA del sodio di bond!**
  - Molti studenti trascurano questo punto decisivo del ciclo del combustibile: negli Stati Uniti, secondo il **Resource Conservation and Recovery Act (`RCRA`, `40 CFR 261.23`)**, il sodio metallico elementare è classificato come **rifiuto pericoloso caratteristico reattivo/piroforico** (reagisce violentemente con acqua e umidità generando `H₂` esplosivo). Di conseguenza, il combustibile esausto **Na-bonded** **NON può essere smaltito direttamente in un deposito geologico**, ma obbliga a un costoso trattamento elettrometallurgico (*pyroprocessing / electrorefining*, come quello sviluppato da DOE/INL per il combustibile EBR-II) per rimuovere e immobilizzare il sodio in forme ceramiche stabili!
- **Concetto e lettura dello schema vettoriale (4 cerchi concentrici):**
  - La geometria ribalta completamente il concetto della Slide 3: dall'esterno verso l'interno vediamo (1) **Guaina `HT9 / ODS` (senza sodio liquido)**; (2) un **sottilissimo gap di gas Elio (`< 25–50 µm`, verde)** come bond termico inerte; (3) un **anello cilindrico cavo di combustibile `U–10Zr` (`55% Smeared Density`, blu)**; (4) un grande **foro/vuoto centrale (*Central Void*, bianco)** per assorbire lo swelling **verso l'interno (*inward swelling relief*)**, esattamente come abbiamo già visto accadere sperimentalmente nel Pannello A della Slide 6 (`[10]`)!
- **Perché il gap di elio deve essere strettissimo (`< 25–50 µm`)?** Perché la conducibilità termica dell'elio gassoso ($k_{\text{He}} \approx 0.25\text{–}0.30\ \text{W/(m}\cdot\text{K)}$) è circa **200 volte più bassa** di quella del sodio liquido (`~65 W/(m·K)`): se il gap fosse largo `0.38 mm` come nella barra Na-bonded di Slide 3, il salto termico al BOL fonderebbe lo slug! Riducendo il gap a `< 25–50 µm` (e ottenendo il contatto meccanico diretto combustibile-guaina quasi subito sotto dilatazione termica, `[10]` p. 2), si contiene il $\Delta T$ senza sodio piroforico — pagando però una **densità di metallo pesante inferiore (`55%` vs `75%` SD)** e tolleranze costruttive del gap molto stringenti (*He-gap QA*).

### 9.4 `LEVER 04` (*Advanced Cladding*) — *`9Cr-ODS` Cladding (`Fe-9Cr-0.13C-2W-0.2Ti-0.35Y₂O₃`)*
- **Come superare finalmente il tetto di creep dell'HT9 (`650 °C`) senza rinunciare al reticolo BCC anti-swelling?**
  - La risposta della metallurgia nucleare avanzata (sviluppata pionieristicamente da JAEA/JNC in Giappone `[16]` e studiata a livello internazionale `[7]`, `[9]`) è l'acciaio martensitico **`9Cr-ODS`** (*Oxide Dispersion Strengthened*), con composizione esatta **`Fe–9Cr–0.13C–2W–0.2Ti–0.35Y₂O₃` (wt%)**.
  - **Perché `9 wt% Cr` invece dei `12 wt% Cr` dell'HT9?** Per scendere esattamente sulla/sotto la soglia di precipitazione della fase fragile `α′` ricca di Cr vista in Slide 8 (`> 9 wt% Cr`), abbattendo il rischio di infragilimento a bassa temperatura!
  - **Come si fabbrica (*PM/MA*)?** Poiché l'ossido di ittrio (`Y₂O₃`) è insolubile nell'acciaio liquido, non può essere colato in fonderia: si utilizza la **metallurgia delle polveri con alligazione meccanica (*PM/MA* — *Powder Metallurgy / Mechanical Alloying*)**, macinando ad alta energia polveri metalliche + `Y₂O₃` in mulini a sfere e consolidandole tramite pressatura isostatica a caldo (HIP) / estrusione a caldo e laminazione a freddo con ricotture intermedie. Durante il processo, `Y`, `Ti` e `O` si auto-assemblano in una dispersione ultra-densa ($\sim 10^{23}\text{–}10^{24}\ \text{m}^{-3}$) di **nano-ossidi coerenti/semi-coerenti `Y–Ti–O` (`Y₂Ti₂O₇` / `Y₂TiO₅`) grandi appena `1–3 nm`**! A differenza dei carburi `M₂₃C₆` dell'HT9 che si ingrossano sopra `600 °C`, i nano-ossidi `Y–Ti–O` sono termodinamicamente così stabili da **non ingrossarsi neppure a `700–800 °C`**!
- **Lettura dello schema vettoriale (due meccanismi fisici simultanei nella matrice BCC):**
  1. **Orowan Dislocation Bowing (`~700 °C`, linea blu tratteggiata arcuata):** Sotto sforzo di creep ad alta temperatura, le dislocazioni che cercano di scorrere vengono fisicamente ancorate dai nano-ossidi rossi `Y–Ti–O` (`1–3 nm`) e sono costrette a incurvarsi tra particelle vicinissime (*meccanismo di Orowan*, sforzo critico $\Delta\tau \propto G b / \lambda$, enorme perché la distanza media $\lambda$ è nanometrica!), innalzando la temperatura utile di creep della guaina fino a **`~700 °C`** (`+50 °C` netti oltre l'HT9, che si traducono in maggiore rendimento termodinamico del ciclo o maggiore margine operativo!).
  2. **Interfacial He Trapping (pallini verdi di elio attorno agli ossidi rossi):** L'enorme area interfacciale tra i nano-ossidi `Y–Ti–O` e la matrice BCC agisce da trappola distribuita ad altissima affinità per gli atomi di elio da trasmutazione `(n,α)` e i difetti puntuali: l'elio viene sequestrato in micro-bolle innocue **sull'interfaccia dei nano-ossidi all'interno dei grani**, impedendogli di migrare ai bordi di grano (linee grigie nello schema), prevenendo così sia il rigonfiamento da vuoti oltre `200 dpa` sia l'infragilimento intergranulare da elio ad alta temperatura!
  - **Vincolo produttivo:** Come anticipato in Slide 4, richiede saldatura allo stato solido **`PRW`** (`[16]`) e ha costi molto elevati di fabbricazione del tubo (`PM/MA`).

*Ponte logico verso la Slide 10:* Ora abbiamo sul tavolo **tutte le opzioni possibili** — dal benchmark europeo ad ossidi (`MOX / 15-15Ti`) all'opzione scartata (`316SS-D9`), fino alle tre configurazioni metalliche crescenti (`Stage 1A`, `Stage 1B`, `Stage 2`). Per prendere una decisione ingegneristica oggettiva, le mettiamo tutte fianco a fianco nella **Tabella Comparativa di Trade-Off** della Slide 10!

---

## SLIDE 10 — Tabella Comparativa di Trade-Off (*Comparative Trade-Off Table*)

**Takeaway chiave:** *Fuel selection balances NRC licensing maturity against thermal margin and waste.*  
**Fonti primarie verificate:** `NUREG/CR-7305` `[2]`, `PNNL-35642` `[3]`, `Janney (2018)` `[4]`, `IAEA-TECDOC-1689` `[7]`, `Xie et al. (2018)` `[15]`.

La tabella sintetizza in cinque righe gerarchiche l'intera matrice decisionale ingegneristica. Esaminiamo **ogni singola riga** e motiviamo scientificamente ogni voce:

1. **Riga 1 — `MOX / 15-15Ti` (`External Benchmark`, grigio ardesia):**
   - *Vantaggi:* Fabbricazione ossidi/LWR matura ed estesa eredità europea SFR/LFR (Phénix, Superphénix, progetti ASTRID e MYRRHA, `[7]`).
   - *Svantaggi:* Conducibilità termica **`8–10×` più bassa** (`~2–4` vs `~32 W/(m·K)`), densità di metalli pesanti inferiore (`~9.7` vs `~14.4 g_HM/cm³` teorici) e **nessuna sinergia con il bond in sodio (*no Na-bond synergy*)**.
   - **Perché il MOX NON può usare il bond in sodio liquido?** Perché il sodio liquido reagisce chimicamente con l'ossido `(U,Pu)O₂` (specie in presenza di ossigeno libero) formando **urano-plutonato di sodio `Na₃(U,Pu)O₄`**, un composto a bassissima densità che causa un enorme rigonfiamento chimico volumetrico e la rottura immediata della guaina! Perciò il MOX in un SFR è *costretto* a usare un bond a elio (perdendo i vantaggi termici del sodio e subendo un grande *Doppler swing* nei transitori).
   - *Fattori limitanti:* **Margine di temperatura al centro pastiglia** (elevato $\Delta T$ radiale che avvicina alla fusione a ~2700 °C e accumula enorme calore immagazzinato) e **void swelling dell'acciaio austenitico `15-15Ti` oltre `~120 dpa`** (analogo al `D9` visto in Slide 8!).

2. **Riga 2 — `U-10Zr (Na) / 316SS-D9` (`Rejected`, rosso):**
   - *Vantaggi:* Elevata resistenza al creep iniziale (struttura FCC), nessuna DBTT a bassa temperatura, ampia base di dati storica dei primi cicli EBR-II.
   - *Svantaggi:* Severo **void swelling FCC** dopo l'incubazione (`~1%/dpa` sopra 45–90 dpa, Slide 8) e **lisciviazione del nichel / FCCI accelerata** (eutettici `Ln–Ni` bassofondenti).
   - *Fattore limitante:* **Void swelling**, che impone un tetto invalicabile attorno a **`~10 at%` BU**, incompatibile con l'inviluppo `100–200 dpa` di Aurora. **Scartato.**

3. **Riga 3 — `U-10Zr (Na) / HT9` (`Stage 1A / Launch`, blu — Baseline di Lancio):**
   - *Vantaggi:* **`< 2%` void swelling a `200 dpa`**, solida **base di dati NRC di `1,262` barre** (`NUREG/CR-7305`, 404 EBR-II + 858 FFTF, Appendice A), altissima conducibilità `k_th` del metallo e del bond Na.
   - *Svantaggi:* *Wastage* FCCI ad alto burnup/alta temperatura (Slide 7) e **rifiuto piroforico regolamentato RCRA** a fine vita per il sodio di bond (che impone *electrorefining* anziché smaltimento diretto).
   - *Fattori limitanti:* **Creep dell'HT9 `> 650 °C`** ed **eutettico `U–Fe` (`725 °C`)** nei transitori. È comunque l'**unica opzione immediatamente licenziabile** nel breve periodo (2027–2030)!

4. **Riga 4 — `U-10Zr (Na + Barrier) / HT9` (`Stage 1B Upgrade`, blu — Evoluzione Incrementale):**
   - *Vantaggi:* Inserisce una **barriera interna ID** (Lever 01: liner Zr o coating Cr/V/TiN) sulla stessa guaina `HT9` già qualificata, tagliando il *wastage* FCCI ed estendendo il burnup (da `~10` verso `~14 at%`) senza dover riprogettare l'intero nocciolo né la saldatura TIG!
   - *Svantaggi:* Costo aggiuntivo del processo di rivestimento interno, modesta penalizzazione neutronica da assorbimento parassita (comunque trascurabile in spettro veloce per spessori di `20–50 µm`), ma **permane il tetto di creep dell'HT9 a `650 °C`** (e il sodio RCRA).
   - *Fattori limitanti:* **Creep termico HT9 `> 650 °C`** e qualifica di adesione/continuità del liner (*liner bonding QA*, vedi il dilemma Oh 2024 su Zr-liner vs Cr-coating).

5. **Riga 5 — `Annular U-10Zr (He, Pd/Sn) / Barrier + 9Cr-ODS` (`Stage 2 Target`, verde — Obiettivo di Lungo Termine):**
   - *Vantaggi:* **Zero rifiuti piroforici RCRA da sodio**, resistenza a creep fino a **`~700 °C`** (`Y–Ti–O` Orowan bowing), **basso rischio di fase `α′`** (`9Cr` invece di `12Cr`), e controllo completo dell'FCCI (dopanti + barriera).
   - *Svantaggi:* Conducibilità di gap più bassa (**`k_He`** $\ll k_{\text{Na}}$), minore caricamento di metalli pesanti (**`55%` SD** contro `75%` SD, che richiede più arricchimento o nocciolo leggermente più grande), tubi **PM/MA** molto costosi e **basso TRL** (*Technology Readiness Level*) regolatorio.
   - *Fattori limitanti:* Qualifica della saldatura **`PRW`** (con UT dedicata, Seki 2004), controllo di qualità del **gap di elio `< 25–50 µm`** (*He-gap QA*), e soprattutto un **margine residuo di soli `~25 °C`** tra la temperatura operativa della guaina (`~700 °C`) e la temperatura dell'eutettico `U–Fe` (`~725 °C`), che rende la barriera interna **non opzionale, ma assolutamente obbligatoria**!

*Ponte logico verso la Slide 11:* Dalla tabella emerge una conclusione cristallina: **nessun singolo concetto vince su tutte le dimensioni oggi**. L'ingegneria reale non sceglie tra "licenziabile subito ma limitato" e "ottimale sulla carta ma a basso TRL": costruisce invece una **Roadmap a Due Stadi** con proposte R&D mirate e colli di bottiglia dichiarati con onestà intellettuale!

---

## SLIDE 11 — Selezione, Opinione Ingegneristica e Limitazioni (*Selection, Engineering Opinion & Limitations*)

**Takeaway chiave:** *Two-stage roadmap pairs near-term NRC licensability with high-T core performance.*  
**Fonti primarie verificate:** `NUREG/CR-7305` `[2]`, `Xie et al. (2018)` `[15]`, `Seki et al. (2004)` `[16]`, `[Extra-01]`–`[Extra-11]`.

### 11.1 Lettura Guidata dello Schema della Roadmap a Due Stadi (Sinistra)

Lo schema vettoriale traccia la traiettoria temporale e tecnologica raccomandata a Oklo Inc.:

- **Blocco Superiore Blu — `STAGE 1 — Near-Term Commercial (2027–2030)` (`AURORA LAUNCH → 1B`):**
  - **`1A Launch`:** `U-10Zr (Na) / Bare HT9` operato conservativamente a **`≤ 620 °C`** (lasciando `30 °C` di margine extra sotto il cap `650 °C` e `40 °C` sotto le rotture `X447` a `660 °C`!) fino a **`~10 at%` BU**, interamente coperto dal database NRC di `1,262` barre di `NUREG/CR-7305` (`75%` SD, `< 2%` swelling). Questo consente ad Aurora di ottenere la licenza e andare in esercizio commerciale senza ritardi R&D.
  - **`1B Upgrade`:** Una volta qualificata la barriera interna (es. *lead test assemblies* nei primi cicli di Aurora, esattamente in linea con la strategia Oklo discussa con l'NRC nel Pre-App Meeting `[Extra-02]`!), si introduce il rivestimento **`+ Zr/Cr Barrier`** sulla stessa guaina `HT9`, estendendo il burnup verso **`~14 at%`** (riducendo costi del ciclo combustibile).

- **Ponte Centrale Ambra — `R&D Bridge` (le 4 pietre miliari indispensabili per passare allo Stage 2):**
  1. **`Barrier Qual.`** (irraggiamento integrale e PIE distruttivo di barriere ID su tubi a lunghezza reale);
  2. **`Solid-State PRW Welds`** (qualifica statistica della saldatura a resistenza pressurizzata su `9Cr-ODS` + protocollo UT);
  3. **`He-Gap QA`** (fabbricazione e controllo non distruttivo su larga scala di tolleranze `< 25–50 µm` tra anello U-10Zr e guaina);
  4. **`TREAT (INL)`** — **Transient Reactor Test Facility** presso l'Idaho National Laboratory! **Perché `TREAT` è cruciale?** Perché i test stazionari in ATR/EBR-II/FFTF non testano i transitori incidentali veloci (TOP/LOF): solo un reattore impulsato come `TREAT` può sottoporre barre prototipali (specie `9Cr-ODS` + barriera + combustibile anulare dopato) a rampe di potenza estreme fino e oltre i `725 °C` per dimostrare all'NRC il margine contro la liquefazione eutettica e la rilocazione del combustibile!

- **Blocco Inferiore Verde — `STAGE 2 — Next-Gen Core Optimization` (`HIGH-T / Na-FREE`):**
  - **`Annular U-10Zr (He, Pd/Sn) / Barrier + 9Cr-ODS`:** Guaina operabile fino a **`~700 °C`**, burnup **`> 15 at%`**, **`Zero RCRA Na Waste`**, combinando sollievo dallo swelling verso l'interno (`55%` SD), ancoraggio nanometrico `1–3 nm Y–Ti–O`, intrappolamento chimico `PdLn / Sn–Ln` e barriera ID contro l'eutettico `U–Fe` a `725 °C`.

### 11.2 Analisi delle Due Proposte R&D Originali e dei Colli di Bottiglia (3 Box a Destra)

#### Box 1 (Blu) — *R&D PROPOSAL 01 • ALD/CVD Duplex Inner Barrier*
Questa è una proposta di ingegneria delle superfici **fisicamente rigorosa** che risolve due problemi reali ignorati dalle soluzioni semplicistiche:
1. **Il problema geometrico della deposizione interna (`L/D > 150`):** Una barra combustibile ha diametro interno `ID = 5.7 mm` e lunghezza attiva `~0.9–1.0 m` (o `2.0–2.5 m` per l'intera guaina), cioè un rapporto d'aspetto **`L/D > 150`** (`1000 / 5.7 ≈ 175`!). Le tecniche fisiche da fase vapore **PVD** (*Physical Vapor Deposition*, come sputtering o evaporazione), essendo processi in linea di vista (*line-of-sight*), **NON riescono a rivestire uniformemente l'interno di un tubo così lungo e stretto!** Al contrario, l'**ALD** (*Atomic Layer Deposition*, reazioni superficiali chimiche auto-limitanti a strati atomici) e la **CVD** (*Chemical Vapor Deposition*) o l'**elettrodeposizione a corrente pulsata** riescono a penetrare e rivestire in modo perfettamente conforme cavità ad altissimo `L/D`!
2. **Il problema fisico del *fission-recoil range* (`7–10 µm`):** Un sottilissimo film ceramico ALD (`Y₂O₃` o `TiN`, decine/centinaia di nanometri) è un'eccellente barriera diffusiva contro `Ln/U/Fe`, ma se esposto direttamente al combustibile verrebbe immediatamente perforato e rimescolato balisticamente (*ballistic mixing*) dai frammenti di fissione pesanti (~80–100 MeV), che hanno una **distanza di arresto (*fission-recoil range*) di `~7–10 µm`**! Ecco l'idea dell'architettura **Duplex**: si deposita prima un **sotto-strato barriera ceramico `ALD` (`Y₂O₃ / TiN`)** direttamente sulla parete interna della guaina, e lo si protegge lato combustibile con uno **strato metallico duttile/sacrificale di almeno `≥ 20 µm`** (superiore a `2×` il range di rinculo di `7–10 µm`!) di **`Cr` elettrodeposto/CVD oppure `V/Zr` via CVD**, che assorbe integralmente il danno balistico dei frammenti di fissione preservando intatta la barriera chimica sottostante contro il *wastage* da lantanidi e la liquefazione eutettica `U–Fe` a `725 °C`!

#### Box 2 (Verde) — *R&D PROPOSAL 02 • Recycled-Pd Doping in Annular Fuel*
- Sfrutta una **sinergia circolare unica del modello industriale di Oklo (Slide 2)**: durante l'*electrorefining* del combustibile metallico riciclato di EBR-II (che Oklo userà già per Aurora!), i metalli nobili prodotti di fissione — incluso il **palladio (`Pd`)** — vengono separati e recuperati! Anziché acquistare costoso Pd commerciale vergine, si propone di **riciclare il Pd nobile recuperato dal piroprocesso** come dopante (`~1–4 wt% Pd`, scalato al burnup target) direttamente nello slug **anulare He-bonded**.
- **Domanda d'esame ("Ma aggiungere 1–4% di Palladio nel combustibile non rovina la neutronica assorbendo neutroni?"):** Nei reattori termici (LWR) sarebbe effettivamente un veleno neutronico importante, ma in uno **spettro neutronico veloce (SFR)** le sezioni d'urto di cattura radiativa $(n,\gamma)$ dei metalli nobili come `Pd` crollano di ordini di grandezza: quindi l'impatto neutronico di `1–4 wt% Pd` è **modesto e gestibile** (inoltre il Pd di fissione stabile/a lunga vita si accumula comunque fisiologicamente durante il burnup!), mentre il guadagno chimico (intrappolamento dei lantanidi come **`PdLn / Pd₄Ln₃`** + eliminazione totale del sodio **RCRA**) è enorme!

#### Box 3 (Ambra) — *KEY BOTTLENECKS • Eutectic Margin, Joining & Scale-Up*
Con approccio critico da ingegnere senior, il box dichiara apertamente i **quattro veri colli di bottiglia** dello Stage 2 senza nasconderli:
1. **Margine ristrettissimo all'eutettico (`~25 °C`):** Anche se la `9Cr-ODS` resiste meccanicamente a creep fino a **`~700 °C`**, l'eutettico `U–Fe` resta pur sempre a **`~725 °C`** (la `9Cr-ODS` è pur sempre a base `Fe`!)! Operare a `700 °C` lascia solo **`~25 °C` di margine** alla liquefazione in transitorio — il che dimostra che la `9Cr-ODS` **non può mai essere usata nuda** con `U-10Zr`, ma richiede **obbligatoriamente** una barriera ID affidabile!
2. **Qualifica della saldatura allo stato solido `PRW`:** La saldatura a fusione ingrossa i nano-ossidi `Y–Ti–O`, quindi occorre qualificare a norma NRC sia il processo `PRW` sia il controllo `UT` dei micro-difetti capillari (`[16]`).
3. **Costo e scalabilità industriale della fabbricazione `PM/MA` dei tubi `9Cr-ODS`:** Macinazione meccanica, consolidamento, estrusione e trafilatura di tubi sottili senza cricche e con anisotropia controllata restano oggi molto più costosi dei tubi convenzionali in `HT9`.
4. **Controllo qualità del gap di elio (`< 25–50 µm`) e prove di transitorio in `TREAT (INL)`** per chiudere il fascicolo di sicurezza DBA (Goal G2 di `NUREG-2246`).

*Ponte logico verso le Slide 12–14:* Completato l'arco tecnico-decisionale, le ultime tre slide forniscono la strumentazione di riferimento rigorosa: il **Glossario Tecnico completo** (Slide 12), la **Bibliografia Primaria verificata** (Slide 13) e la **Chiusura con sintesi strategica e trasparenza sull'uso dell'AI** (Slide 14).

---
## SLIDE 12 — Glossario Tecnico e Acronimi (*Technical Glossary & Acronyms*)

**Takeaway chiave:** *Key technical acronyms and nuclear materials terminology referenced in this study.*

La Slide 12 funge da dizionario operativo strutturato in **3 colonne bilanciate (`13 / 13 / 13` voci nella configurazione attiva a 14 slide)**, coprendo integralmente ogni acronimo che compare nel deck:

### Colonna 01 — *Reactor, Pin & Licensing*
- **SFR** (*Sodium Fast Reactor*): Reattore a neutroni veloci raffreddato a sodio liquido (`T_m = 98 °C`, `T_eb = 883 °C` a 1 atm).
- **HM** (*Heavy Metal*): Metallo pesante fissile/fertile (`U`, `Pu`, attinidi) al netto di leganti leggeri (`Zr`) o ossigeno (`O`).
- **SD** (*Smeared Density*): Rapporto tra l'area/volume del combustibile e lo spazio interno disponibile nella guaina (`75%` nel baseline Na-bonded; `55%` nell'anulare He-bonded).
- **PICT** (*Peak Inner Cladding Temperature*): Temperatura massima sulla parete interna della guaina (`≤ 650 °C` stazionario per HT9).
- **BOL** (*Beginning of Life*): Inizio vita del combustibile fresco nel nocciolo (prima dello swelling e della chiusura gap).
- **LHGR** (*Linear Heat Generation Rate*): Potenza termica lineare per unità di lunghezza della barra (`40–55 kW/m`).
- **TD** (*Theoretical Density*): Densità teorica cristallografica al 100% priva di porosità (`~16.0 g/cm³` per U-10Zr; `~11.0 g/cm³` per MOX).
- **BU / FIMA** (*Burnup / Fissions per Initial Metal Atom*): Frazione percentuale di atomi iniziali di metallo pesante fissionati (`1 at% BU ≈ 1% FIMA ≈ 9.5–10 GWd/MTHM`).
- **L/D** (*Length-to-Diameter Aspect Ratio*): Rapporto tra lunghezza e diametro interno di un tubo (`> 150` per la guaina da `5.7 mm` ID, che preclude il PVD).
- **NRC / NUREG** (*U.S. Nuclear Regulatory Commission / Technical Report*): Autorità di sicurezza nucleare USA e serie dei suoi rapporti normativi (`NUREG-2246`, `NUREG/CR-7305`).
- **A3F / INL** (*Aurora Fuel Fabrication Facility / Idaho National Laboratory*): Impianto di fabbricazione combustibile Oklo situato presso il laboratorio nazionale DOE in Idaho.
- **NSDA / PDSA** (*Nuclear Safety Design Agreement / Preliminary Documented Safety Analysis*): Approvazioni di sicurezza DOE/INL conseguite da Oklo A3F (Nov–Dic 2025).
- **RCRA** (*Resource Conservation and Recovery Act*): Normativa federale ambientale USA (`40 CFR 261.23`) che classifica il sodio metallico come rifiuto pericoloso reattivo/piroforico, vietandone lo smaltimento geologico diretto.

### Colonna 02 — *Materials, Irradiation & Degradation*
- **dpa** (*Displacements Per Atom*): Misura adimensionale del danno da irraggiamento (numero medio di volte in cui ciascun atomo viene spostato dal proprio sito reticolare).
- **FCC / BCC** (*Face- / Body-Centered Cubic*): Reticoli cristallini cubico a facce centrate (`316SS/D9`, alto bias → alto swelling, no DBTT) e cubico a corpo centrato (`HT9/ODS`, basso bias → `< 2%` swelling, presente DBTT).
- **F/M** (*Ferritic / Martensitic Steel*): Acciaio ferritico-martensitico ad alto cromo (`9–12 wt% Cr`), come `HT9`.
- **CW** (*Cold-Worked*): Lavorato a freddo (es. `20% CW 316SS`), per aumentare la densità iniziale di dislocazioni e ritardare l'incubazione dello swelling.
- **FGR** (*Fission Gas Release*): Frazione di gas di fissione (`Xe, Kr`) rilasciata dallo slug nel plenum (`70–80%` nel metallico U-10Zr).
- **FCMI** (*Fuel-Cladding Mechanical Interaction*): Spinta meccanica del combustibile rigonfiato contro la guaina.
- **FCCI / CCCI** (*Fuel- / Coolant-Side Cladding Chemical Interaction*): Degrado chimico della guaina rispettivamente sul lato interno (combustibile/lantanidi) e sul lato esterno (sodio refrigerante).
- **CD** (*Carbon Depletion*): Strato decarburato della guaina in cui la perdita di carbonio dissolve `M₂₃C₆` trasformando la martensite in ferrite debole.
- **FP** (*Fission Product Layer*): Strato interno di reazione tra prodotti di fissione (lantanidi) e ferro della guaina (`Ln–Fe` + `σ-FeCr`).
- **σ-FeCr / α′** (*Brittle Sigma Fe–Cr / Cr-Rich Alpha-Prime Phase*): Due distinte fasi fragili ricche di cromo — la `σ-FeCr` precipita ad alta temperatura nella zona FCCI impoverita di Fe (Slide 7); la `α′` precipita sotto `~400–475 °C` negli acciai con `> 9 wt% Cr` guidando lo shift `ΔDBTT` (Slide 8).
- **DBTT** (*Ductile-to-Brittle Transition Temperature*): Temperatura di transizione tra frattura duttile ad alta energia e frattura fragile per clivaggio.
- **ODS** (*Oxide Dispersion Strengthened*): Acciaio rinforzato tramite dispersione nanometrica di ossidi refrattari (`1–3 nm Y–Ti–O`).
- **PM/MA** (*Powder Metallurgy / Mechanical Alloying*): Processo di metallurgia delle polveri e alligazione meccanica necessario per fabbricare leghe `ODS`.

### Colonna 03 — *Fabrication, Testing & Facilities*
- **VIM** (*Vacuum Induction Melting*): Fusione a induzione sotto vuoto per produrre la lega `U-10Zr` ad alta purezza.
- **QA** (*Quality Assurance*): Assicurazione qualità e controllo delle tolleranze costruttive.
- **GTAW / TIG** (*Gas Tungsten Arc / Tungsten Inert Gas Welding*): Saldatura ad arco con elettrodo infusibile di tungsteno in gas inerte (He), standard per `HT9`.
- **PWHT** (*Post-Weld Heat Treatment*): Trattamento termico post-saldatura (`~750 °C` localizzato sul lato plenum) per rinvenire la martensite fragile della HAZ.
- **HAZ** (*Heat-Affected Zone*): Zona termicamente alterata adiacente al cordone di saldatura.
- **PRW** (*Pressurized Resistance Welding*): Saldatura a resistenza pressurizzata allo stato solido, indispensabile per `9Cr-ODS`.
- **ECT / UT** (*Eddy-Current / Ultrasonic Testing*): Controlli non distruttivi a correnti indotte (vuoti nel bond Na) e ultrasuoni (bond Na e micro-cricche capillari in saldature `PRW`).
- **SEM-EDS / PIE** (*Scanning Electron Microscopy–Energy Dispersive Spectroscopy / Post-Irradiation Examination*): Microscopia elettronica a scansione con mappatura elementare chimica eseguita in cella calda su combustibile irraggiato.
- **EBR-II / FFTF** *(sostituiti dinamicamente da **BISON** e **GCC / SCC** quando è attiva la slide opzionale `legacy-db`)*: I due reattori veloci sperimentali statunitensi (*Experimental Breeder Reactor-II* a INL e *Fast Flux Test Facility* a Hanford) che forniscono la base storica dei `1,262` pin qualificati; `BISON` è il codice agli elementi finiti di performance del combustibile di INL, mentre `GCC / SCC` sono i suoi modelli termoidraulici di canale (*Generic / Sodium Coolant Channel*).
- **PVD / CVD / ALD** (*Physical / Chemical Vapor / Atomic Layer Deposition*): Tecniche di deposizione di film sottili; solo CVD e ALD superano il limite *line-of-sight* su tubi `L/D > 150`.
- **TREAT** (*Transient Reactor Test Facility, INL*): Reattore di prova impulsato di INL dedicato alla simulazione di transitori incidentali severi (TOP/LOF).
- **TRL** (*Technology Readiness Level*): Scala (1–9) di maturità tecnologica per il deployment industriale e regolatorio.

---

## SLIDE 13 — Riferimenti Primari (*Primary References*)

**Takeaway chiave:** *Primary peer-reviewed literature and regulatory reports supporting this case study.*

La bibliografia della Slide 13 raggruppa **16 fonti primarie verificate** in due pannelli bilanciati (`8 + 8`), ciascuna dotata nella web-app di link diretti e tag di navigazione bidirezionale verso le slide in cui è citata:
- **Pannello Sinistro — *Regulatory Reports, Handbooks & Industrial Basis (`[1]–[8]`)*:** Quadro regolatorio NRC (`[1] NUREG-2246`, `[2] NUREG/CR-7305`), fenomeni di degrado PNNL (`[3] PNNL-35642`), manuale proprietà metallurgiche INL (`[4] Janney 2018`), validazione BISON e metallografia `DP04` ANL (`[5] Miao et al. 2021`), metallurgia F/M e curve Charpy/swelling ORNL (`[6] Klueh 2004; 2018`), manuale internazionale fabbricazione e Fig. 3.4 (`[7] IAEA-TECDOC-1689`), e stato reale industriale Oklo A3F / NRC FQR (`[8] Oklo / DOE-INL 2025–2026`).
- **Pannello Destro — *Peer-Reviewed Journal Literature (`[9]–[16]`)*:** Mappa 3D materiali (`[9] Was et al. 2019`), diagramma di fase U–Zr e PIE anulare SEM-EDS (`[10] Yao et al. 2023`), prospettiva storica USA EBR-II/FFTF (`[11] Crawford et al. 2007`), FCCI in FFTF MFF-3/5 (`[12] Carmack et al. 2016`), test micromeccanici e fase `σ-FeCr` nell'FCCI (`[13] Wang et al. 2022`), microstruttura duct HT9 a 155 dpa in FFTF (`[14] Sencer et al. 2009`), immobilizzazione lantanidi con dopanti (`[15] Xie et al. 2018`), e saldatura PRW su `9Cr-ODS` (`[16] Seki et al. 2004`).

In aggiunta, l'archivio locale **`content/extra-backup-sources.md`** conserva **13 ulteriori PDF ufficiali (`[Extra-01]`–`[Extra-13]`)** (lettere ADAMS NRC Oklo 2025–2026, studi KAERI su Cr-coating vs Zr-liner e nitrurazione plasma, irraggiamento ATR `AFC-4C-R5`, studi INL su `Pd` e `Sn`, ottimizzazione BISON `X447` e PIE FFTF `MFF3`) pronti a supporto di qualsiasi domanda di approfondimento in sede di discussione!

---

## SLIDE 14 — Chiusura e Dichiarazione AI (*Closing & AI Disclosure*)

**Takeaway chiave:** *Staged metallic fuel deployment enables licensable SFRs now and hotter cores next.*

La slide conclusiva sigilla il messaggio strategico dell'intera presentazione in un'unica frase di sintesi: **l'approccio a stadi (*Stage 1A → Stage 1B → Stage 2*) consente di portare subito in esercizio reattori SFR licenziabili con la base `U-10Zr / HT9` e, in parallelo, qualificare le tecnologie (barriere duplex, combustibile anulare He-bonded dopato, `9Cr-ODS` saldato PRW) per noccioli più caldi, a più alto burnup e privi di rifiuti piroforici RCRA**. In calce, la dichiarazione di trasparenza accademica (*AI Disclosure*) esplicita con rigore che gli strumenti di intelligenza artificiale hanno supportato la strutturazione bibliografica, il layout e la rifinitura linguistica, mentre **tutti i dati tecnici, i limiti di fase, i calcoli e le micrografie sono stati verificati indipendentemente sulle fonti primarie**.

---

# APPENDICE A — Slide Opzionale di Backup Q&A (`legacy-db`): Database Storico di Irraggiamento (EBR-II & FFTF)

> **Nota di configurazione:** Questa slide (`data-slide-id="legacy-db"`) è disabilitata di default nella presentazione attiva a 14 slide (`const DISABLED_SLIDES = ["legacy-db"]` in `deck.js`) per rispettare i tempi serrati dell'esposizione orale (10 minuti), ma **i suoi dati alimentano direttamente le Slide 2, 7, 8, 10 e 11** ed è immediatamente riattivabile. Conoscerne a fondo i 4 KPI e il grafico di profilometria è un'arma micidiale durante il Q&A!

**Takeaway chiave:** *1,262 U-10Zr/HT9 pins (up to 14–20 at%) establish steady-state qualification basis.*  
**Fonti primarie verificate:** `NUREG/CR-7305` (Table 2-5, p. 26) `[2]`, `Miao et al. (2021) ANL/CFCT-21/19` `[5]`, `Crawford et al. (2007)` `[11]`, `Paaren et al. (2022)` `[Extra-12]`.

### A.1 Analisi dei 4 KPI di Qualifica Storica
1. **`US Heritage (EBR-II + FFTF)` — `> 130,000 Pins`:** Oltre `130,000` barre metalliche complessive irraggiate nel programma veloce USA (incluso il vecchio driver fuel `U-5Fs` di EBR-II), di cui **`> 13,600` barre della famiglia moderna `U–Zr / U–Pu–Zr`** (`[11]`).
2. **`NRC Basis (NUREG/CR-7305)` — `1,262 Pins`:** Il sottoinsieme specifico della combinazione esatta **`U-10Zr / HT9`** compilato in Tabella 2-5 di `NUREG/CR-7305` (`[2]` p. 26): esattamente **`404` pin in `11` esperimenti EBR-II** (`X425`: 34, `X429`: 12, `X430`: 28, `X431`: 8, `X432`: 7, `X447`: 23, `X448`: 68, `X449`: 61, `X450`: 61, `X451`: 65, `X496`: 37 → somma = `404`) + **`858` pin in `7` esperimenti FFTF** (`MFF1A`: 8, `MFF-1`: 5, `MFF-2..6`: 5 × 169 = 845 → somma = `858`; totale = **`1,262` pin**!).
3. **`Peak Burnup` — `Up to ~20 at%` (`~190–200 GWd/MTHM`):** Raggiunto fino a **`19.3–20 at%` in EBR-II** (es. `X425` = `19.3 at%` a `590 °C` senza rotture!) e **`14.3 at%` in FFTF** (`MFF-2`, 169 pin a lunghezza commerciale `91.4 cm`, `618 °C`, zero rotture!).
4. **`Breach Limit (EBR-II X447)` — `660 °C PICT`:** L'esperimento accelerato ad alta temperatura **`EBR-II X447`** (progettato apposta per testare il limite superiore di temperatura dell'HT9!) ha registrato **2 rotture di guaina (`DP70` e `DP75`) a `660 °C` PICT e `~10 at%` BU**, dimostrando l'azione combinata di `FCCI + creep` e stabilendo il cap stazionario a **`650 °C`**.

> **Domanda trabocchetto da esame ("In Tabella 2-5 di NUREG/CR-7305 anche `EBR-II X429` mostra 2 rotture a `600 °C` e `14.4 at%`: non contraddice la frase 'zero strain-induced breaches for ≤75% SD below 17 at% BU, 370–615 °C'?"):**
> **Risposta impeccabile (verificata direttamente su `NUREG/CR-7305` p. 25 `[2]`):** No! Come riportato esplicitamente a pag. 25 di `NUREG/CR-7305`, *"`EBR-II X429` was an experiment designed to investigate fabrication variables"* — includeva cioè pin con variabili di fabbricazione fuori specifica nominale (es. alta smeared density / parametri sperimentali intenzionali) — mentre nel campo nominale **`≤ 75%` SD, `< 17 at%` BU, `370–615 °C`** non si è registrata alcuna rottura indotta da deformazione della guaina! Gli unici cedimenti rappresentativi della guaina `HT9` nominale sono quelli di `X447` a `660 °C` (`[5]` p. 14).

### A.2 Lettura Dettagliata del Grafico — Profilometria Guaina HT9 vs Modello BISON (*EBR-II X447/A*, Miao et al. 2021 `[5]`)

#### Cosa vediamo concretamente nei pannelli `(a) DP04` e `(b) DP11` (e nei gemelli rotti `(c) DP70` e `(d) DP75` del file sorgente)
- **Asse orizzontale:** `Axial Position (z/L)` da `0.0` a `2.0`, dove **`z/L = 0.0 → 1.0`** è l'intera altezza della **colonna attiva di combustibile**, e **`z/L = 1.0 → 2.0`** è il **plenum superiore dei gas di fissione**.
- **Asse verticale:** `Cladding OD (mil)` da `230` a `236 mil` (`1 mil = 0.001 in = 25.4 µm`, quindi **`230 mil = 5.842 mm`** è il diametro esterno iniziale della guaina EBR-II, spessa `0.381 mm = 15 mil`). Un aumento da `230` a `233.5–234.5 mil` corrisponde esattamente a una **deformazione diametrale del `~1.5–2.0%`**!
- **Punti sperimentali:** Rombi gialli (`Contact Profilometry`) e cerchi azzurri (`Laser Profilometry`) misurati dopo l'irraggiamento sui pin non rotti **`DP04`** e **`DP11`**.
  - Tra `z/L = 0.0` e `0.6`, il diametro resta praticamente piatto attorno a `230.2 mil` (deformazione trascurabile).
  - Avvicinandosi a **`z/L ≈ 1.0` (apice superiore della colonna di combustibile)**, i dati sperimentali mostrano un **picco acutissimo ("a pinna di squalo") fino a `~233.6 mil` in `DP04` e `~234.4 mil` in `DP11`** (`~1.5–2%` di strain)! Oltre `z/L = 1.0` (nel plenum, dove non c'è combustibile né FCCI!), il diametro ricade subito vicino al valore iniziale.
- **Perché il picco cade proprio a `z/L ≈ 1.0` e non a metà colonna (`z/L = 0.5`) dove il flusso neutronico è massimo?**
  - **Risposta termoidraulica fondamentale!** Il sodio refrigerante entra dal basso (`z/L = 0`) freddo (`~370 °C`) e risale verso l'alto assorbendo calore lungo tutta la colonna di combustibile: raggiunge quindi la **temperatura massima proprio in cima alla colonna combustibile (`z/L ≈ 1.0`)**, dove il combustibile è ancora a contatto con la guaina! Lì convergono contemporaneamente il **massimo wastage FCCI/CCCI** e la **massima velocità di creep termico**! (Ecco perché nei pin `DP70` e `DP75` — pannelli c e d — lo strain supera il `3%` e la guaina si rompe esattamente a `z/L ≈ 1.0`!).
- **Confronto cruciale tra le 4 curve simulate dal codice `BISON`:**
  - **Linee tratteggiate (`w/o Degradation` — rosso GCC, blu SCC):** Senza modellare il *wastage* chimico `FCCI/CCCI`, BISON prevede un rigonfiamento minuscolo (`~231–231.5 mil`, meno dello `0.5%`), **sottostimando clamorosamente** il picco sperimentale!
  - **Linee continue (`w/ Degradation` — rosso GCC, blu SCC):** Quando Miao et al. (`[5]` pp. 15–16) introducono in BISON la funzione di degrado meccanico $F_{\text{degr}}(r)$ che azzera la capacità portante degli strati `FCCI + CCCI` (usando il modello **`SCC` = *Sodium Coolant Channel***, che stima meglio la temperatura locale del sottocanale caldo rispetto al più semplice **`GCC` = *Generic Coolant Channel***), la curva blu continua **centra in pieno il picco sperimentale a `z/L ≈ 1.0`!**
  - **Significato scientifico definitivo:** È la prova matematica incrociata tra **Slide 7** (metallografia `DP04`) e **Slide 8** (creep dell'HT9): **senza l'assottigliamento chimico FCCI/CCCI, l'HT9 non si sarebbe deformato né rotto a `660 °C`**; è la **sinergia `wastage FCCI → aumento di σ_θ → accelerazione di creep`** a governare la vita utile della barra!

---

# APPENDICE B — Audit di Coerenza Cross-Slide e Chiarimenti sui Dettagli Sottili

Per garantire che non esista alcuna apparente contraddizione durante la presentazione o l'esame orale, riportiamo qui la verifica incrociata dei **5 punti sottili** su cui un commissario attento potrebbe chiedere chiarimenti:

1. **Tre diversi diametri esterni di barra citati in slide diverse (`6.9 mm`, `6.60 mm`, `5.84 mm`):**
   - **Slide 3 (`6.9 mm` OD / `0.6 mm` wall / `5.7 mm` ID / `4.94 mm` fuel OD):** È la geometria di riferimento commerciale della serie FFTF III.b / **`NUREG/CR-7305`** (`[2]` p. 19), su cui si basa il nostro caso studio Aurora.
   - **Slide 4 Fig. 3.4 (`6.60 mm` OD / `0.45 mm` wall):** È una geometria rappresentativa di classe SFR dal manuale **`IAEA-TECDOC-1689`** (`[7]`), scelta perché illustra con precisione quotata il principio costruttivo del giunto conico `2°` / interferenza TIG, ed è esplicitamente etichettata in didascalia come *"representative 6.60 mm OD / 0.45 mm wall SFR pin class"*.
   - **Slide 7 & Appendice A (`230 mil = 5.84 mm` OD / `0.381 mm` wall):** È la geometria storica dei pin **`EBR-II X447/A` (`DP04, DP11, DP70, DP75`)** (`[2]` p. 22, `[5]`). Avendo una parete più sottile (`381 µm` vs `600 µm` di `NUREG/CR-7305`), la rottura di `DP70/DP75` a `660 °C` costituisce un riferimento ancor più severo e **conservativo** per fissare il limite `PICT ≤ 650 °C` su una barra commerciale da `600 µm`!
2. **Densità teorica di `U-10Zr` (`15.5–16.0 g/cm³` vs `16.2 g/cm³`):**
   - `NUREG/CR-7305` Table III.b (`[2]` p. 19) riporta un valore nominale tabellare di `16.2 g/cm³`, mentre la rassegna critica sperimentale del *Metallic Fuels Handbook* (`Janney 2018` `[4]`) documenta **`~16.0 g/cm³`** a temperatura ambiente (`20 °C`) e **`~15.5 g/cm³`** alla temperatura operativa (`650 °C`, per dilatazione termica). La presentazione usa coerentemente il dato sperimentale verificato `15.5–16.0 g/cm³` (`~14.4 g_HM/cm³` a `16.0 g/cm³`).
3. **Pin *solido Na-bonded* (`75%` SD) vs immagine SEM-EDS di pin *anulare He-bonded* (`55%` SD) in Slide 6:**
   - La didascalia e la legenda della Slide 6 dichiarano in modo totalmente trasparente che la Figura 11 (`[10]`) è un pin **anulare He-bonded a `3.3%` FIMA**, mentre lo Step `04` specifica esplicitamente **`Na Infiltration (Baseline Pin): In Na-bonded pins...`**. Questa scelta crea inoltre un ponte visivo diretto verso la **Lever 03 (Slide 9)**, dimostrando sul campo come funziona l'*inward swelling* del concetto anulare!
4. **Due fasi ricche in cromo diverse (`σ-FeCr` in Slide 7 vs `α′` in Slide 8):**
   - Non vanno mai confuse all'esame! **`σ-FeCr`** (Slide 7) è un intermetallico tetragonale fragile che precipita **ad alta temperatura (`> 600 °C`) nella sola zona FCCI** quando i lantanidi sottraggono ferro arricchendo localmente il cromo; **`α′`** (Slide 8) è una fase BCC coerente ricca di cromo che precipita **a bassa temperatura (`< 400–475 °C`) in tutta la massa degli acciai con `> 9 wt% Cr`** (come `HT9` al `12% Cr`) sotto irraggiamento, causando l'infragilimento `ΔDBTT ≈ +155 °C` (evitato scendendo a `9Cr` nella lega `9Cr-ODS` di Slide 9).
5. **Coerenza assoluta della finestra di temperatura across all slides (`400–650 °C` → `≤ 620 °C` Stage 1A → `~700 °C` Stage 2 → `~725 °C` Eutettico):**
   - **Limite inferiore (`~400 °C`):** sopra la `DBTT` saturata dell'HT9 (`~+120 °C`, Slide 8), garantendo piena duttilità in esercizio.
   - **Target conservativo Stage 1A (`≤ 620 °C`, Slide 11):** margine extra di `30 °C` sotto il cap regolatorio (`650 °C`) e `40 °C` sotto le rotture `X447` (`660 °C`), dentro la fascia storica `370–615 °C` a zero rotture.
   - **Cap regolatorio HT9 (`650 °C`, Slide 2, 3, 7, 8, 10):** convergenza di `FCCI wastage` (`X447` a `660 °C`) e crollo di `creep` (`M₂₃C₆` coarsening + lath recovery sopra `600–650 °C`).
   - **Target Stage 2 `9Cr-ODS` (`~700 °C`, Slide 9, 10, 11):** abilitato dai nano-ossidi `1–3 nm Y–Ti–O`, ma a soli **`~25 °C`** dalla **liquefazione eutettica `U–Fe` (`~725 °C`, Slide 7)** → ragione fisica incontrovertibile per cui la **barriera interna ID** rimane indispensabile anche sullo Stage 2!
