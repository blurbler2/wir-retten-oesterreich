# 10 Stündliche Dunkelflaute-Simulation

**Warum dieses Kapitel?** Das Monatsmodell sagt: 23 TWh Winterlücke, 10 TWh
Nettoimport, 9 GW Importkapazität. Die Stundensimulation sagt: **Die Energie
stimmt, die Leistung nicht.** Mit 9 GW Import und 1,5 TWh H₂-Reserve bleiben
**1,2 TWh Last ungedeckt** – 481 Stunden im Jahr, Spitze 6,9 GW.

Das ist der wichtigste Blindspot des ganzen Plans: **Der Winter ist kein
Mengenproblem, sondern ein Leistungs- und Speicherproblem.**

---

## 1. Methode

| Baustein | Umsetzung |
|---|---|
| Wetter | Open-Meteo/ERA5 2024, 9 österreichische Standorte, stündlich |
| Auflösung | 8.784 Stunden (Schaltjahr 2024) |
| PV | Globalstrahlung × Performance Ratio 0,85, auf 38 TWh / 36,2 GW kalibriert |
| Wind | Leistungskurve (3–12–25 m/s), auf 28 TWh / 12,2 GW kalibriert |
| Wasser | Saisonprofil, 70 % Laufwasser / 30 % Speicher, 48 TWh |
| Last | Temperatur + Tagesgang + Industrie + E-Autos, 131,2 TWh, Peak 24,9 GW |
| Speicher | Hydro 3 TWh / 6 GW, Batterie 40 GWh / 10 GW, H₂ 1,5 TWh / 2 GW |
| Import | 9 GW (Szenario A), 2 GW (B), 0 GW (C) |
| Dispatch | Must-run → Hydro → Batterie → H₂ → Import → Lastabwurf |

```mermaid
flowchart LR
  A[Wind, PV, Laufwasser, Biomasse] --> B[Residuallast]
  B --> C{Residual > 0?}
  C -->|ja| D[Speicherhydro]
  D --> E[Batterie]
  E --> F[Demand Response]
  F --> G[H2-Reserve]
  G --> H[Import]
  H --> I[Lastabwurf]
  C -->|nein| J[Überschuss]
  J --> K[Batterie laden]
  K --> L[DR laden]
  L --> M[H2-Elektrolyse]
  M --> N[Export / Abregelung]
```

**Datenkritik:** Wetter ist real (ERA5), Last und Wasser sind synthetisch, aber
auf Jahreswerte kalibriert. Das Modell ist kein Netzmodell: keine Engpässe,
keine Spannung, keine Intraday-Märkte, keine Nachfrageflexibilität. Es prüft
die **Physik der Bilanz**, nicht die Netzsicherheit im Detail.

---

## 2. Ergebnisse

### Basisfälle

| Kennzahl | A 9 GW | B 2 GW | C 0 GW | D kein H₂ | E PV 31/Wind 24 |
|---|---:|---:|---:|---:|---:|
| Importe (TWh) | 19,5 | 11,5 | 0,0 | 20,1 | 24,0 |
| Exporte (TWh) | 8,3 | 8,3 | 8,3 | 8,2 | 4,1 |
| **Lastabwurf (TWh)** | **1,17** | **9,21** | **20,70** | **1,35** | **1,78** |
| Stunden mit Lastabwurf | 481 | 1.857 | 5.837 | 534 | 729 |
| Max. Lastabwurf (GW) | 6,9 | 13,9 | 15,9 | 7,4 | 6,9 |
| Max. Residuallast (GW) | 18,0 | 18,0 | 18,0 | 18,0 | 18,0 |
| Schlimmste 14 Tage (TWh) | 4,3 | 4,3 | 4,3 | 4,3 | 4,5 |
| Längste Dunkelflaute (h) | 42 | 42 | 42 | 42 | 89 |

### Was hilft?

| Kennzahl | A 9 GW | H 15 GW | I 3 TWh H₂ | J 15 GW + 3 TWh H₂ |
|---|---:|---:|---:|---:|
| Lastabwurf (TWh) | 1,17 | **0,01** | 1,07 | **0,01** |
| Stunden mit Lastabwurf | 481 | 17 | 423 | 17 |
| Max. Lastabwurf (GW) | 6,90 | 0,90 | 6,90 | 0,90 |
| Importe (TWh) | 19,5 | 20,7 | 18,8 | 19,9 |

**Reserve:** Mit **12 GW Kuppel + 6 GW inländischer Reserve** (Modell S)
sinkt der Lastabwurf auf **0,00 TWh** (0 h; Importe 19,7 TWh,
Reserve 0,2 TWh). Die Reserve ist die Versicherung, nicht
der Import.

### Demand Response: 3 GW, 24 GWh

DR wird als virtueller Speicher modelliert: Last wird verschoben, nicht
abgeschaltet. 3 GW, 24 GWh Tagespuffer, 90 % Effizienz.

| Kennzahl | A 9 GW | A2 + DR | N + DR 100 GWh | L + 3 TWh H₂ + DR |
|---|---:|---:|---:|---:|
| Lastabwurf (TWh) | 1,17 | 1,17 | 1,16 | 1,07 |
| Max. Lastabwurf (GW) | 6,90 | 6,90 | 6,90 | 6,90 |
| DR-Entlastung (TWh) | 0,00 | 0,15 | 0,34 | 0,15 |

![Demand-Response-Vergleich](../03_Modell/abbildungen/dr_vergleich.png)

**Befund:** DR verschiebt **0,15–0,34 TWh**, senkt den Lastabwurf aber kaum
(1,17 → 1,17). Der Grund ist physikalisch: In einer Dunkelflaute gibt es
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
| Lastabwurf (TWh) | **11,2** | **2,05** | **1,85** |
| Max. Lastabwurf (GW) | 16,7 | 9,7 | 8,7 |
| Längste Serie >15 GW (h) | 212 | 212 | 212 |
| Importe (TWh) | 11,3 | 20,5 | 19,9 |

![Stündliche Bilanz, schlimmste 14 Tage](../03_Modell/abbildungen/stunden_winter.png)

![Speicherstände über das Jahr](../03_Modell/abbildungen/stunden_speicher.png)

![Dauerlinie der Residuallast](../03_Modell/abbildungen/stunden_dauerlinie.png)

---

## 3. Die sechs Erkenntnisse

### 1. Die Jahresenergie stimmt – die Leistung nicht

Das Monatsmodell sagt 23 TWh Winterlücke; die Stundensimulation deckt
**20,7 TWh** davon (19,5 TWh Import + 1,2 TWh Lastabwurf). Die Größenordnung
ist konsistent. Aber die **Verteilung** ist anders: 9 GW Import reichen nicht,
um die Lücke in der Spitze zu schließen.

### 2. 9 GW Import sind zu wenig

Mit 9 GW bleiben **1,2 TWh** ungedeckt, in 481 Stunden, Spitze 6,9 GW.
Mit **15 GW** sinkt der Lastabwurf auf **0,01 TWh**. Die Importkapazität ist
die kritische Größe – nicht die Jahresmenge.

### 3. 3 TWh H₂ allein reicht nicht

3 TWh H₂-Reserve senken den Lastabwurf nur auf 1,07 TWh. Erst
**15 GW + 3 TWh H₂** machen das System robust (0,01 TWh). H₂ ist ein
**Energie**-Baustein, kein **Leistungs**-Baustein.

### 4. Eine 14-Tage-Dunkelflaute ist der echte Stress

Mit 9 GW Import bleiben in einem 14-Tage-Stress **2,1 TWh** ungedeckt; mit
2 GW sind es **11,2 TWh**. Das ist kein Wetterjahr-Problem, sondern ein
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
| Lastabwurf | nicht quantifiziert | 1,2 TWh bei 9 GW; 0,01 TWh bei 15 GW; 0 bei 12 GW + Reserve |
| Kosten | 146 Mrd. € | +2–4 Mrd. € Grenzkuppel/Netz, +1–2 Mrd. € H₂-Speicher |

**Die politische Konsequenz:** „9 GW Import“ war eine Annahme, kein Beweis.
Die Stundensimulation zeigt, dass sie zu knapp ist. Wer 9 GW baut, plant
**1,2 TWh Lastabwurf** ein – das ist kein Blackout, aber Abschaltung von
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
| A 9 GW | 1,13 TWh | 1,72 TWh | 464 h | 662 h | 2006 |
| H 15 GW | 0,01 | 0,04 | 14 h | 55 h | 1996 |
| J 15 GW + 3 TWh H₂ | 0,01 | 0,04 | 9 h | 55 h | 1996 |
| R 9 GW + 6 GW Reserve | 0,01 | 0,04 | 9 h | 55 h | 1996 |
| **S 12 GW + 6 GW Reserve** | **0,00** | **0,00** | **0,1 h** | **2 h** | **2001** |

**Befund:** Das Basisszenario **12 GW Kuppel + 6 GW inländische Reserve**
bleibt in allen 30 Jahren unter **2 h** Lastabwurf — der 3-h-Standard ist
erfüllt. 9 GW bleiben dagegen in jedem Jahr deutlich darüber. Die
Jahresenergie allein hätte das nicht gezeigt.

---

## 6. Was die Simulation nicht kann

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

## 7. Reproduzieren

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
