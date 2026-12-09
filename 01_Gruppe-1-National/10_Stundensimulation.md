# 10 Stündliche Dunkelflaute-Simulation

**Warum dieses Kapitel?** Das Monatsmodell sagt: 23 TWh Winterlücke, 10 TWh
Nettoimport, 9 GW Importkapazität. Die Stundensimulation sagt: **Die Energie
stimmt, die Leistung nicht.** Mit 9 GW Import und 1,5 TWh H₂-Reserve bleiben
**3,4 TWh Last ungedeckt** – 1.023 Stunden im Jahr, Spitze 9,3 GW.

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
| Importe (TWh) | 17,4 | 5,3 | 0,0 | 17,9 | 20,7 |
| Exporte (TWh) | 8,6 | 8,6 | 8,6 | 8,6 | 4,3 |
| **Lastabwurf (TWh)** | **3,40** | **15,5** | **20,8** | **3,7** | **4,3** |
| Stunden mit Lastabwurf | 1.023 | 2.448 | 2.801 | 1.091 | 1.279 |
| Max. Lastabwurf (GW) | 9,3 | 16,3 | 18,3 | 9,9 | 9,9 |
| Max. Residuallast (GW) | 20,6 | 20,6 | 20,6 | 20,6 | 20,6 |
| Schlimmste 14 Tage (TWh) | 4,3 | 4,3 | 4,3 | 4,3 | 4,5 |
| Längste Dunkelflaute (h) | 42 | 42 | 42 | 42 | 89 |

### Was hilft?

| Kennzahl | A 9 GW | H 15 GW | I 3 TWh H₂ | J 15 GW + 3 TWh H₂ |
|---|---:|---:|---:|---:|
| Lastabwurf (TWh) | 3,40 | **0,16** | 3,11 | **0,15** |
| Stunden mit Lastabwurf | 1.023 | 144 | 958 | 128 |
| Max. Lastabwurf (GW) | 9,33 | 3,33 | 9,33 | 3,33 |
| Importe (TWh) | 17,4 | 20,6 | 16,8 | 19,8 |

**Reserve:** Mit **12 GW Kuppel + 6 GW inländischer Reserve** (Modell S)
sinkt der Lastabwurf auf **0,00 TWh** (7 h mit minimalem Restdefizit,
Importe 19,0 TWh, Reserve 1,0 TWh). Die Reserve ist die Versicherung, nicht
der Import.

### Demand Response: 3 GW, 24 GWh

DR wird als virtueller Speicher modelliert: Last wird verschoben, nicht
abgeschaltet. 3 GW, 24 GWh Tagespuffer, 90 % Effizienz.

| Kennzahl | A 9 GW | A2 + DR | N + DR 100 GWh | L + 3 TWh H₂ + DR |
|---|---:|---:|---:|---:|
| Lastabwurf (TWh) | 3,40 | 3,40 | 3,40 | 3,11 |
| Max. Lastabwurf (GW) | 9,33 | 9,33 | 9,33 | 9,33 |
| DR-Entlastung (TWh) | 0,00 | 0,15 | 0,34 | 0,15 |

![Demand-Response-Vergleich](../03_Modell/abbildungen/dr_vergleich.png)

**Befund:** DR verschiebt **0,15–0,34 TWh**, senkt den Lastabwurf aber kaum
(3,40 → 3,40). Der Grund ist physikalisch: In einer Dunkelflaute gibt es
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
| Lastabwurf (TWh) | **17,0** | **4,8** | **4,5** |
| Max. Lastabwurf (GW) | 20,6 | 13,6 | 12,1 |
| Längste Serie >15 GW (h) | 212 | 212 | 212 |
| Importe (TWh) | 5,3 | 18,1 | 17,7 |

![Stündliche Bilanz, schlimmste 14 Tage](../03_Modell/abbildungen/stunden_winter.png)

![Speicherstände über das Jahr](../03_Modell/abbildungen/stunden_speicher.png)

![Dauerlinie der Residuallast](../03_Modell/abbildungen/stunden_dauerlinie.png)

---

## 3. Die sechs Erkenntnisse

### 1. Die Jahresenergie stimmt – die Leistung nicht

Das Monatsmodell sagt 23 TWh Winterlücke; die Stundensimulation deckt
**20,8 TWh** davon (17,4 TWh Import + 3,4 TWh Lastabwurf). Die Größenordnung
ist konsistent. Aber die **Verteilung** ist anders: 9 GW Import reichen nicht,
um die Lücke in der Spitze zu schließen.

### 2. 9 GW Import sind zu wenig

Mit 9 GW bleiben **3,4 TWh** ungedeckt, in 1.023 Stunden, Spitze 9,3 GW.
Mit **15 GW** sinkt der Lastabwurf auf **0,16 TWh**. Die Importkapazität ist
die kritische Größe – nicht die Jahresmenge.

### 3. 3 TWh H₂ allein reicht nicht

3 TWh H₂-Reserve senken den Lastabwurf nur auf 3,07 TWh. Erst
**15 GW + 3 TWh H₂** machen das System robust (0,15 TWh). H₂ ist ein
**Energie**-Baustein, kein **Leistungs**-Baustein.

### 4. Eine 14-Tage-Dunkelflaute ist der echte Stress

Mit 9 GW Import bleiben in einem 14-Tage-Stress **4,8 TWh** ungedeckt; mit
2 GW sind es **17 TWh**. Das ist kein Wetterjahr-Problem, sondern ein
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
| Winterlücke | 23 TWh | 23 TWh **Energie**, aber **20,6 GW Residuallast** |
| Lastabwurf | nicht quantifiziert | 3,4 TWh bei 9 GW; 0,2 TWh bei 15 GW |
| Kosten | 146 Mrd. € | +2–4 Mrd. € Grenzkuppel/Netz, +1–2 Mrd. € H₂-Speicher |

**Die politische Konsequenz:** „9 GW Import“ war eine Annahme, kein Beweis.
Die Stundensimulation zeigt, dass sie zu knapp ist. Wer 9 GW baut, plant
**3,4 TWh Lastabwurf** ein – das ist kein Blackout, aber Abschaltung von
Industrie, Wärmepumpen oder E-Autos. Das muss man ehrlich sagen.

**DR ist kein Ersatz:** 3 GW Demand Response sind für den Peak sinnvoll,
aber sie verschieben nur 0,15 TWh. Wer DR als Winterreserve verkauft,
macht dieselbe Rechnung wie bei „Speicher löst den Winter“ – nur mit anderen
Worten.

---

## 5. Was die Simulation nicht kann

- **Ein Wetterjahr.** 2024 war nicht der kälteste Winter; ein 2017-ähnlicher
  Kälteeinbruch wäre härter. Die Stressvariante ist eine Untergrenze.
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

## 6. Reproduzieren

```bash
cd 03_Modell
python3 stundensimulation.py
```

Erzeugt:
- `data/stunden_2024.csv` (Wetter-Cache)
- `stunden_ergebnisse.csv/.md`
- `stunden_detail_A.csv`
- `abbildungen/stunden_winter.png`, `stunden_speicher.png`,
  `stunden_dauerlinie.png`

Wetter: Open-Meteo Archive API (ERA5), 9 Standorte, 2024.
