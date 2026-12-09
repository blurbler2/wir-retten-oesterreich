# 10 Stündliche Dunkelflaute-Simulation

**Warum dieses Kapitel?** Das Monatsmodell sagt: 23 TWh Winterlücke, 10 TWh
Nettoimport, 9 GW Importkapazität. Die Stundensimulation sagt: **Die Energie
stimmt, die Leistung nicht.** Mit 9 GW Import und 1,5 TWh H₂-Reserve bleiben
**1,49 TWh Last ungedeckt** – 501 Stunden im Jahr, Spitze 8,2 GW.

Das ist der wichtigste Blindspot des ganzen Plans: **Der Winter ist kein
Mengenproblem, sondern ein Leistungs- und Speicherproblem.**

---

## 1. Methode

| Baustein | Umsetzung |
|---|---|
| Wetter | Open-Meteo/ERA5 1995–2024, 9 österreichische Standorte, stündlich |
| Auflösung | 8.760/8.784 Stunden je Jahr (Schaltjahre dynamisch) |
| PV | Globalstrahlung × Performance Ratio 0,85, auf 38 TWh / 36,2 GW kalibriert |
| Wind | Leistungskurve (3–12–25 m/s), auf 28 TWh / 12,2 GW kalibriert |
| Wasser | Saisonprofil, 70 % Laufwasser / 30 % Speicher, 48 TWh |
| Last | 117,4 TWh fix + 13,8 TWh flexible Elektrolyse; Peak 2024 22,7 GW |
| Speicher | Hydro 3 TWh / 6 GW, Batterie 40 GWh / 10 GW, H₂ 1,5 TWh / 2 GW |
| Import | 9 GW (Szenario A), 2 GW (B), 0 GW (C) |
| Dispatch | Must-run → Hydro → Batterie → DR → H₂ → Import → Reserve → Lastabwurf; Überschuss → Elektrolyse → Export → Abregelung |

```mermaid
flowchart LR
  A[Wind, PV, Laufwasser, Biomasse] --> B[Residuallast]
  B --> C{Residual > 0?}
  C -->|ja| D[Speicherhydro]
  D --> E[Batterie]
  E --> F[Demand Response]
  F --> G[H2-Reserve]
  G --> H[Import]
  H --> R[6 GW Reserve]
  R --> I[Lastabwurf]
  C -->|nein| J[Überschuss]
  J --> K[Batterie laden]
  K --> L[DR laden]
  L --> M[Elektrolyse flexibel]
  M --> N[Export / Abregelung]
```

**Datenkritik:** Wetter ist real (ERA5), Last und Wasser sind synthetisch, aber
auf Jahreswerte kalibriert. Das Modell ist kein Netzmodell: keine Engpässe,
keine Spannung, keine Intraday-Märkte; DR ist ein virtueller Speicher. Es prüft
die **Physik der Bilanz**, nicht die Netzsicherheit im Detail.

---

## 2. Ergebnisse

### Basisfälle

| Kennzahl | A 9 GW | B 2 GW | C 0 GW | D kein H₂ | E PV 31/Wind 24 |
|---|---:|---:|---:|---:|---:|
| Importe (TWh) | 19,4 | 11,4 | 0,0 | 20,0 | 23,7 |
| Exporte (TWh) | 8,4 | 8,4 | 8,4 | 8,4 | 4,2 |
| **Lastabwurf (TWh)** | **1,49** | **9,59** | **20,93** | **1,67** | **2,16** |
| Stunden mit Lastabwurf | 501 | 1.833 | 5.767 | 571 | 742 |
| Max. Lastabwurf (GW) | 8,2 | 15,2 | 17,2 | 8,5 | 8,3 |
| Max. Residuallast (GW) | 18,0 | 18,0 | 18,0 | 18,0 | 18,0 |
| Schlimmste 14 Tage (TWh) | 4,3 | 4,3 | 4,3 | 4,3 | 4,5 |
| Längste Dunkelflaute (h) | 42 | 42 | 42 | 42 | 89 |

### Was hilft?

| Kennzahl | A 9 GW | H 15 GW | I 3 TWh H₂ | J 15 GW + 3 TWh H₂ |
|---|---:|---:|---:|---:|
| Lastabwurf (TWh) | 1,49 | **0,04** | 1,36 | **0,04** |
| Stunden mit Lastabwurf | 501 | 40 | 453 | 37 |
| Max. Lastabwurf (GW) | 8,23 | 2,23 | 8,23 | 2,23 |
| Importe (TWh) | 19,4 | 20,9 | 18,8 | 20,1 |

**Reserve:** Mit **12 GW Kuppel + 6 GW inländischer Reserve** (Modell S)
sinkt der Lastabwurf auf **0,00 TWh** (0 h; Importe 19,7 TWh,
Reserve 0,2 TWh). Die Reserve ist die Versicherung, nicht
der Import.

### Demand Response: 3 GW, 24 GWh

DR wird als virtueller Speicher modelliert: Last wird verschoben, nicht
abgeschaltet. 3 GW, 24 GWh Tagespuffer, 90 % Effizienz.

| Kennzahl | A 9 GW | A2 + DR | N + DR 100 GWh | L + 3 TWh H₂ + DR |
|---|---:|---:|---:|---:|
| Lastabwurf (TWh) | 1,49 | 1,49 | 1,49 | 1,36 |
| Max. Lastabwurf (GW) | 8,23 | 8,23 | 8,23 | 8,23 |
| DR-Entlastung (TWh) | 0,00 | 0,15 | 0,34 | 0,15 |

![Demand-Response-Vergleich](../03_Modell/abbildungen/dr_vergleich.png)

**Befund:** DR verschiebt **0,15–0,34 TWh**, senkt den Lastabwurf aber kaum
(1,49 → 1,49). Der Grund ist physikalisch: In einer Dunkelflaute gibt es
keinen Überschuss, den man verschieben könnte. DR ist ein
**Leistungs-/Peak-Werkzeug**, kein Energie- oder Saisonspeicher.

**Trotzdem sinnvoll:** 3 GW DR senken die Spitzenlast, helfen bei der
PV-Mittagsspitze, reduzieren Importrampen und Kosten. Aber sie ersetzen
**nicht** die 12–15 GW Importkapazität oder 3 TWh H₂.

### Stress: 14 Tage Dunkelflaute

Annahme: 10.–24. Jänner, Wind/PV auf 10 % reduziert, Kälte +15 %, Import
begrenzt.

| Kennzahl | F 2 GW | G 9 GW | K 9 GW + 3 TWh H₂ |
|---|---:|---:|---:|
| Lastabwurf (TWh) | **11,72** | **2,53** | **2,32** |
| Max. Lastabwurf (GW) | 17,59 | 10,59 | 10,04 |
| Längste Serie >15 GW (h) | 212 | 212 | 212 |
| Importe (TWh) | 11,18 | 20,38 | 19,82 |

![Stündliche Bilanz, schlimmste 14 Tage](../03_Modell/abbildungen/stunden_winter.png)

![Speicherstände über das Jahr](../03_Modell/abbildungen/stunden_speicher.png)

![Dauerlinie der Residuallast](../03_Modell/abbildungen/stunden_dauerlinie.png)

---

## 3. Die sechs Erkenntnisse

### 1. Die Jahresenergie stimmt – die Leistung nicht

Das Monatsmodell sagt 23 TWh Winterlücke; die Stundensimulation deckt
**20,9 TWh** davon (19,4 TWh Import + 1,5 TWh Lastabwurf). Die Größenordnung
ist konsistent. Aber die **Verteilung** ist anders: 9 GW Import reichen nicht,
um die Lücke in der Spitze zu schließen.

### 2. 9 GW Import sind zu wenig

Mit 9 GW bleiben **1,5 TWh** ungedeckt, in 501 Stunden, Spitze 8,2 GW.
Mit **15 GW** sinkt der Lastabwurf auf **0,04 TWh**. Die Importkapazität ist
die kritische Größe – nicht die Jahresmenge.

### 3. 3 TWh H₂ allein reicht nicht

3 TWh H₂-Reserve senken den Lastabwurf nur auf 1,36 TWh. Erst
**15 GW + 3 TWh H₂** machen das System robust (0,04 TWh). H₂ ist ein
**Energie**-Baustein, kein **Leistungs**-Baustein.

### 4. Eine 14-Tage-Dunkelflaute ist der echte Stress

Mit 9 GW Import bleiben in einem 14-Tage-Stress **2,5 TWh** ungedeckt; mit
2 GW sind es **11,7 TWh**. Das ist kein Wetterjahr-Problem, sondern ein
**europäisches Korrelationsproblem**: Wenn halb Europa gleichzeitig
Dunkelflaute hat, helfen Importe nicht. Dagegen braucht es:
**5–8 TWh H₂-Speicher**, **15+ GW Import** und eine **gesicherte Reserve**
(Gasturbinen auf Biomethan/H₂). DR hilft nur am Rand.

### 5. Demand Response ist Leistung, nicht Energie

3 GW DR mit 24 GWh Puffer verschieben 0,15 TWh; selbst 100 GWh ändern den
Lastabwurf nur um 0,02 TWh. In der Dunkelflaute gibt es nichts zu verschieben.
DR ist **Peak-Shaving**, kein Winterreserve-Ersatz.

### 6. Speicher sind saisonal, nicht nur täglich

Die Speichergrafik zeigt: Hydro füllt sich im Frühjahr, ist im November leer;
H₂ füllt sich im Sommer, ist im November leer. **Die Speicher sind im
Dezember leer, bevor der Winterpeak kommt.** 3 TWh Hydro + 1,5 TWh H₂ sind
kein saisonaler Speicher – sie sind ein Puffer.

---

## 4. Was das für den Plan ändert

| Position | Bisher | Neu |
|---|---|---|
| Importkapazität | 9–10 GW | **12–15 GW** (DR ersetzt sie nicht) |
| Demand Response | nicht modelliert | **3 GW / 24 GWh** für Peak-Shaving |
| H₂-Reserve | 1–2 TWh | **3 TWh** (Stress: 5–8 TWh) |
| Winterlücke | 23 TWh | 23 TWh **Energie**, aber **18,0 GW Residuallast** |
| Lastabwurf | nicht quantifiziert | 1,5 TWh bei 9 GW; 0,04 TWh bei 15 GW; 0 bei 12 GW + Reserve |
| Kosten | 146 Mrd. € | +2–4 Mrd. € Grenzkuppel/Netz, +1–2 Mrd. € H₂-Speicher |

**Die politische Konsequenz:** „9 GW Import“ war eine Annahme, kein Beweis.
Die Stundensimulation zeigt, dass sie zu knapp ist. Wer 9 GW baut, plant
**1,5 TWh Lastabwurf** ein – das ist kein Blackout, aber Abschaltung von
Industrie, Wärmepumpen oder E-Autos. Das muss man ehrlich sagen.

**DR ist kein Ersatz:** 3 GW Demand Response sind für den Peak sinnvoll,
aber sie verschieben nur 0,15 TWh. Wer DR als Winterreserve verkauft,
macht dieselbe Rechnung wie bei „Speicher löst den Winter“ – nur mit anderen
Worten.

---

## 5. Mehrjahres-ERA5: 1995–2024

Ein Wetterjahr ist keine Adäquanzanalyse. Mit 30 ERA5-Jahren (9 Standorte,
stündlich; Cache in `03_Modell/data/wetter_*.parquet`) ergibt sich eine
Verteilung statt einer Punktzahl. Aufruf: `make sim-voll`.

| Szenario | EENS Mittel | EENS max | LOLE Mittel | LOLE max | schlechtestes Jahr |
|---|---:|---:|---:|---:|---:|
| A 9 GW | 1,43 TWh | 2,18 TWh | 505 h | 723 h | 2006 |
| H 15 GW | 0,03 | 0,15 | 32 h | 128 h | 2007 |
| J 15 GW + 3 TWh H₂ | 0,02 | 0,15 | 20 h | 128 h | 2007 |
| R 9 GW + 6 GW Reserve | 0,02 | 0,15 | 20 h | 128 h | 2007 |
| **S 12 GW + 6 GW Reserve** | **0,00** | **0,00** | **0 h** | **0 h** | **1995** |

### Reserve-Sweep: wie viel inländische Reserve?

Bei **12 GW Kuppelkapazität** und 3 TWh H₂ wurde die Reserve in 1-GW-Schritten
über 30 Jahre simuliert:

| Reserve | LOLE Mittel | LOLE p95 | LOLE max | Jahre ≤ 3 h |
|---:|---:|---:|---:|---:|
| 0 GW | 162 h | 257 h | 292 h | 0/30 |
| 2 GW | 49 h | 88 h | 214 h | 0/30 |
| 4 GW | 7 h | 20 h | 68 h | 18/30 |
| 5 GW | 1,8 h | 10,6 h | 14 h | 23/30 |
| **6 GW** | **0 h** | **0 h** | **0 h** | **30/30** |

**Antwort:** **6 GW inländische Reserve** sind das Minimum für LOLE ≤ 3 h in
allen 30 Jahren. Bei 5 GW bleiben 14 h im schlechtesten Jahr; bei 4 GW 68 h.
Grafiken: `folie_lole_30a.png`, `folie_eens_30a.png`, `folie_reserve.png`;
Daten: `reserve_summary.csv`, `reserve_sweep.csv`.

### Hydro-Klimasensitivität

48 TWh Wasserkraft × 0,9 = **−4,8 TWh**. Über 30 Jahre:

| Szenario | Hydro 1,0 | Hydro 0,9 | Hydro 0,8 (Dürre) |
|---|---:|---:|---:|
| A 9 GW, LOLE max | 723 h | **801 h** | **902 h** |
| S 12+6 GW, LOLE max | 0 h | **3 h** | **11 h** |
| S 12+6 GW, Jahre ≤ 3 h | 30/30 | **30/30** | **26/30** |

**Befund:** −10 % ist am Rand des Standards; S hält ihn noch (max 3 h).
Das Dürre-Szenario −20 % verletzt ihn in 4 von 30 Jahren (max 11 h). Dafür
braucht es zusätzliche Reserve/Importe oder eine gesicherte Hydro-Reserve.
Daten: `hydro_summary.csv`, `hydro_sensitivitaet.csv`; Grafik:
`folie_hydro_sensitivitaet.png`.

**Befund:** Das Basisszenario **12 GW Kuppel + 6 GW inländische Reserve**
bleibt in allen 30 Jahren bei **0 h** Lastabwurf — der 3-h-Standard ist
erfüllt. 9 GW bleiben dagegen in jedem Jahr deutlich darüber. Die
Jahresenergie allein hätte das nicht gezeigt.

---

## 6. Wärmepumpen-Kältespitze (COP(T))

Die WP-Last ist nicht mehr linear zur Temperatur. `wp_cop(T)` rechnet
Carnot × 0,45 mit Vorlauf 40 °C, Deckel 4,5; unter −18 °C läuft der
Heizstab (COP 1). Die Jahresmenge bleibt auf 28 TWh elektrisch kalibriert,
aber die Stundenform ändert sich: Kälte wird zur Spitze.

- **Ohne Begrenzung** ergäbe die naive COP(T)-Kurve bei −19,6 °C (2003)
  eine **54-GW-WP-Spitze** — kein Stromsystem, sondern ein Rechenartefakt
  fehlender Gebäudespeicher.
- **Mit Hybrid-Backup** ist die WP-Stromlast auf **12 GW** gedeckelt; oberhalb
  übernimmt ein Kessel. Das ist die modellierte Designspitze.
- 2024: WP-Maximum **12 GW** bei −6,7 °C; 30 Jahre: kältester Tag 2003 mit
  −19,6 °C, WP am Cap, Residuallast 51,9 GW vor Flexibilität.
- Grafik: `03_Modell/abbildungen/folie_wp_kaeltespitze.png`
- Daten: `03_Modell/wp_spitze.csv` (pro Jahr), `wp_spitze.md`.

**B4-Fazit:** Die Kältespitze ist real, aber sie ist ein **Leistungs- und
Backup-Problem**, kein Energieproblem. 12 GW elektrische WP plus Kessel/
Speicher sind etwas anderes als 1,5 Mio. WP ohne Hybrid.

---

## 7. Was die Simulation nicht kann

- **30 Wetterjahre, aber ein Datensatz.** ERA5 1995–2024 ist eine
  historische Verteilung, keine Klimaprojektion. Ein 2017-ähnlicher
  Kälteeinbruch bleibt eine Stressvariante.
- **Keine Nachfrageflexibilität.** 2–3 GW Lastmanagement würden den
  Lastabwurf deutlich senken; das Modell nutzt sie nicht.
- **Keine Netzengpässe.** 15 GW Import nützen nichts, wenn die Leitung nicht
  dorthin führt.
- **Keine Intraday-Märkte, keine Pumpspeicher-Optimierung, keine
  Kraftwerksfahrpläne.**
- **Keine Klimawandel-Effekte** (mehr Hitze, weniger Schnee, veränderte
  Windmuster).

**Fazit:** Die Simulation ist ein **Stress-test**, keine Prognose. Sie zeigt
die Größenordnung und die richtige Stellschraube: **Leistung, nicht Jahresmenge.**

---

## 8. Reproduzieren

```bash
uv run python 03_Modell/wetter_cache.py --jahre 1995-2023
uv run python 03_Modell/stundensimulation.py
uv run python 03_Modell/stundensimulation.py --jahre 1995-2024
```

Erzeugt:
- `data/stunden_2024.csv` + `data/wetter_1995..2023.parquet` (Cache)
- `stunden_ergebnisse.csv/.md`, `stunden_detail_A.csv`
- `adaequanz_30a.csv`, `adaequanz_summary.csv` (Mehrjahreslauf)
- `abbildungen/stunden_winter.png`, `stunden_speicher.png`,
  `stunden_dauerlinie.png`

Wetter: Open-Meteo Archive API (ERA5), 9 Standorte, 1995–2024.
Der Cache ist committed; `make sim-voll` läuft offline.
