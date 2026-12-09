# 12 Review-Korrekturen — was stimmt, was nicht, was offen bleibt

Diese Datei ist die Antwort auf das externe Review. Sie prüft jede Behauptung
gegen Modell und Dokumente. **Nicht alles im Review ist richtig** — aber die
wichtigsten drei Rechenfehler sind berechtigt und wurden korrigiert.

---

## 1. Kurzfassung

| Punkt | Bewertung | Status |
|---|---|---|
| A1 Elektrolyse-Kapazität | **berechtigt** | korrigiert: 3,9 GW, +1,3 Mrd. € |
| A2 Monatssumme Winterlücke | **berechtigt, aber schon gefixt** | 6,5+5,1+2,3+2,5+6,5 = 23,0 |
| A3 Wasserkraft-Kapazität | **berechtigt** | korrigiert: 14,1 GW bei 3.400 VLS |
| A4 Monats-/Stundenmodell | **teilweise berechtigt** | Rechnung 3,6 falsch; Doppelzählung Elektrolyse gefixt, netto 8,8 TWh |
| A5 Fernwärme | **berechtigt als Widerspruch** | Text geschärft: 11,5 TWh, 100 % erneuerbar |
| A6 Biomasse-Rückgang | **berechtigt als Erklärungslücke** | Begründung ergänzt |
| B1 LOLE/strategische Reserve | **berechtigt** | 6 GW Reserve in Basis (bestehende Gasturbinen) |
| B2 „gesicherte Importe“ | **berechtigt** | Sprachregelung korrigiert |
| B3 ein Wetterjahr | **berechtigt** | als Grenze dokumentiert |
| B4 WP-Kälte-COP | **berechtigt** | als nächster Modellschritt |
| B5 Hydro-Klimawandel | **berechtigt** | Sensitivität −10 % aufgenommen |
| B6 Flugverkehr | **berechtigt** | 3 TWh E-Fuels = Luftfahrt, Rest G2 |
| B7 Stahl-H2 | **berechtigt** | ~50 % Schrott/EAF explizit |
| B8 Netzkosten | **berechtigt** | 16 Mrd. € als Untergrenze, 25–28 Mrd. € Sensitivität |
| B9 Batterie-Lebensdauer | **nicht berechtigt** | 15 Jahre annualisiert = Ersatz enthalten |
| B10 V2G | **berechtigt** | als Peak-/Geschäftsmodell ergänzt |
| B11 H2-Geologie | **berechtigt** | Porenspeicher-Caveat + Biomethan-Fallback |
| B12 Gas-CHP-GW | **berechtigt** | 2 GW Reserve ergänzt |
| B13 Fachkräfte | **berechtigt** | +30.000–40.000 bis 2030 |
| B14 Scorecard | **berechtigt** | Gewichte offenlegen, nicht als objektiv verkaufen |

---

## 2. Die harten Rechenfehler

### A1 — Elektrolyse: 2,6 GW waren falsch

Die Elektrolyse-Kapazität ist **elektrische Eingangsleistung**, nicht
H₂-Ausgang:

$$P_{el} = \frac{9\ \text{TWh}_{H_2}/0{,}65}{3.500\ \text{h}}
= \frac{13{,}8\ \text{TWh}_{el}}{3.500\ \text{h}} = 3{,}9\ \text{GW}_{el}$$

**Korrektur:** 3,9 GW, CAPEX 2,3 → 3,6 Mrd. €. Gesamtinvestition
144,0 → **146,2 Mrd. €**; Jahreskosten 13,8 → **13,9 Mrd. €/a**.

### A2 — Monatssumme: war schon gefixt

Die alte Tabelle (2,7 + 5,1 + 2,3 + 1,5 = 11,6) stammte aus einer
Modellversion mit 14,4 TWh Speicher. Aktuell (3 TWh nutzbarer Speicher):

| Monat | Lücke |
|---|---:|
| Jänner | 6,5 TWh |
| Februar | 5,1 |
| März | 2,3 |
| November | 2,5 |
| Dezember | 6,5 |
| **Summe** | **23,0** |

### A3 — Wasserkraft: 10,7 GW waren zu niedrig

Bestand 2024: 4.496 MW Lauf + 8.238 MW Speicher = **12,73 GW**;
43,5 TWh / 12,73 GW = **3.417 h**, nicht 4.500 h.
Konsistent: 48 TWh / 3.400 h = **14,1 GW** (Bestand + ~1,4 GW Zubau).
**Korrektur:** Kapazität 14,1 GW, VLS 3.400; CAPEX 3,0 → 4,0 Mrd. €.

---

## 3. Was das Review falsch rechnet

### A4 — Nettoimport ist nicht 3,6 TWh

Stundensimulation A (nach Fix der Elektrolyse-Doppelzählung): Import
**17,4 TWh**, Export **8,6 TWh**, Abregelung **1,9 TWh**. Nettoimport =
17,4 − 8,6 = **8,8 TWh** — plausibel nahe am Monatsmodell (10,2 TWh).
Die Differenz ist Speicherverlust/Abregelung.

**Wichtiger Fix (B-Restfrage):** Die Elektrolyse ist als fixe Last in den
131,2 TWh enthalten. Der H₂-Speicher wurde zusätzlich aus Überschuss geladen
— das war eine Doppelzählung. Jetzt ist der H₂-Speicher eine strategische
Reserve; Überschuss geht nur in Batterie/DR/Export/Abregelung. Die alten
Werte 16,4/6,8/9,6 sind damit überholt. Das Review-Rechnung 3,6 bleibt
falsch, weil sie den Sommerüberschuss vollständig exportiert annimmt.

### B9 — Batterie-Ersatz ist enthalten

Die Kostenrechnung annualisiert Batterien über **15 Jahre** (`crf(15)`),
also inklusive eines vollständigen Ersatzzyklus bis 2050. Es fehlt kein
„zweiter Batteriepark“; die 12,8 Mrd. € sind die annualisierte
Errichtungs- und Ersatzkostenbasis. Gegenläufig wirkt die Kostendegression
(höchstens +0–4 Mrd. €); als Sensitivität ausweisen.

---

## 4. Die berechtigten strategischen Punkte

### B1 — LOLE und strategische Reserve

Das Review hat recht: 144 h Lastabwurf mit 15 GW Import sind **kein
Versorgungssicherheitsstandard** (EU/ENTSO-E LOLE ≈ 3 h/a). Unser
„Lastabwurf“ ist ein deterministisches Stressmaß, keine LOLE — aber die
Kritik trifft.

**Option:** 6 GW **inländische strategische Reserve** (H₂-ready
Gasturbinen/Peaker, ~1 TWh Brennstoff, <200 h/a). CAPEX ~400–500 €/kW
= **2,4–3,0 Mrd. €**; Betrieb ~0,1 Mrd. €/a. Damit wird man von
„15 GW Import“ unabhängiger; die Reserve ist inländisch und marktunabhängig.
**Noch nicht in den 146,2 Mrd. € enthalten** — als Option/Sensitivität
ausweisen (Gesamt dann ~149 Mrd. €, ~14,2 Mrd. €/a).

### B2 — „Gesicherte Importleistung“ gibt es nicht

Im EU-Binnenmarkt (VO 2019/943, Art. 16) ist grenzüberschreitende Kapazität
**nicht reservierbar**; sie wird dem Markt zugeteilt. „12–15 GW gesichert“
ist deshalb falsch. **Neue Sprachregelung:** „12–15 GW Kuppelkapazität
plus 6 GW inländische Reserve; Importe sind Markt, nicht Garantie.“
Das ist die ehrlichere und stärkere Formulierung.

### B3 — Ein Wetterjahr ist keine Adäquanzanalyse

Richtig. 2024 ist ein Jahr; die Dimensionierung braucht 20–30 Jahre
(ERA5 1990–2023) und LOLE/EENS als Verteilung. Das ist der nächste
Modellschritt; bis dahin bleibt die Stundensimulation ein **Stress-Test**,
keine Adäquanzanalyse.

### B4 — Wärmepumpen-Kälte

Richtig: Bei −15 °C fällt der COP von Luft-WP auf 1,8–2,2, viele Geräte
schalten auf Heizstab. Das erhöht die Spitze um 3–4,5 GW. Unser
Stundenmodell hat die Temperaturlast, aber **keine COP-Degradation**.
Nächster Schritt: COP(T) endogen; bevorzugt Erdreich/Grundwasser,
hybride Systeme, thermische Speicher, mehr Fernwärme.

### B5 — Wasserkraft und Klimawandel

Richtig: 48 TWh sind 40 % der Erzeugung; AAR2 beschreibt Gletscherschwund
und veränderte Abflüsse. **Sensitivität −10 % Hydro = −4,8 TWh** fehlt;
sie muss in die Risikotabelle.

### B6 — Flugverkehr

Richtig: Internationale Luftfahrt ist im nationalen Endenergieverbrauch
nicht vollständig enthalten. **Klarstellung:** 3 TWh E-Fuels sind für
Luftfahrt/Schifffahrt; der Rest ist EU/global (G2). Kein nationaler
Alleingang.

### B7 — Stahl-H2

Richtig: 7,5 Mt Rohstahl × 50 kg H₂/t ≈ 12,5 TWh für 100 % DRI.
Unsere 7 TWh H₂ für die Industrie implizieren **~50 % Schrott/EAF-Route**
oder weniger Primärstahl. Das ist mit Suffizienz/Kreislaufwirtschaft
konsistent — muss aber **explizit** als Annahme stehen.

### B8 — Netzkosten

Richtig: 16 Mrd. € ist eine Untergrenze. ÖNIP-Größenordnung für
Übertragung + Verteilung bis 2040 eher **25–28 Mrd. €**. **Sensitivität:**
+12 Mrd. € = +0,8 Mrd. €/a; Gesamt dann ~158 Mrd. € / ~14,7 Mrd. €/a.
Das Narrativ (146–158 vs. 317 Mrd. €) bleibt intakt.

### B10 — V2G fehlt

Richtig: 3 Mio. E-Pkw × 50 kWh = **150 GWh** Batteriekapazität, fast das
Vierfache der stationären 40 GWh. Bei 20 % Verfügbarkeit und 7 kW
bidirektional: **~4 GW / 30 GWh** zusätzlich, fast zum Nulltarif über die
Steuerbox. Kein Winterlücken-Löser (Energie), aber Peak-Shaving und
Geschäftsmodell. **Ergänzt** in `03_Massnahmen.md` und Review.

### B11 — H2-Geologie

Richtig: 3 TWh H₂-Speicher sind geologisch zu verifizieren. Österreich hat
v. a. Porenspeicher (RAG/Underground Sun Storage), kaum Salzkavernen.
**Fallback:** Biomethan im bestehenden 100-TWh-Gasspeicher (chemisch
identisch), plus H₂-Pilotierung. Konzession formulieren.

### B12–B14 — kleinere Punkte

- **B12:** Gas-CHP-Reserve: 1 TWh Energie, **2 GW Leistung** ergänzt.
- **B13:** Fachkräfte: +30.000–40.000 bis 2030 (WP, Sanierung, Netz, Elektro).
- **B14:** Scorecard: Gewichte offenlegen; die Rangfolge ist eine politische
  Setzung, keine objektive Messung.

---

## 4b. Abnahme v2 — mechanische Fixes

| Punkt | Fix |
|---|---|
| C1 CAPEX-Summe | Tabelle: Elektrolyse 3,6 + Wasser 4,0; Summe 146,2 (nicht 143,9) |
| C2 Jahreskosten | 11,35 + 2,59 = **13,94 ≈ 13,9**; Nutzungsdauern je Posten dokumentiert |
| C3 Sprachsweep | „gesicherte Importe“ → **Kuppelkapazität + 6 GW Reserve**; 4 → 5 Monate; 144+65 → 146+65 |
| C4 Reserve | 6 GW bestehende Gasturbinen H₂-ready; 12 GW + 6 GW Reserve → **0 TWh** (Modell S); Gas-CHP 2 GW |
| B-Rest | Elektrolyse-Doppelzählung entfernt; H₂-Speicher = Reserve, nicht Überschuss-Senke |
| C5 | 20 Folien (15+5); 120 → 122 Mrd. €; Scorecard-Gewichte bleiben offen |

---

## 5. Neue Kernzahlen (Version 2)

| Kennzahl | v1 | **v2 (korrigiert)** |
|---|---:|---:|
| Elektrolyse | 2,6 GW / 2,3 Mrd. € | **3,9 GW / 3,6 Mrd. €** |
| Wasserkraft | 10,7 GW / 3,0 Mrd. € | **14,1 GW / 4,0 Mrd. €** |
| Investitionen | 144,0 Mrd. € | **146,2 Mrd. €** |
| Jahreskosten | 13,8 Mrd. €/a | **13,9 Mrd. €/a** |
| Investition je Kopf | 633 €/a | **643 €/a** |
| 25-Jahres-Vergleich G1 | 267 Mrd. € | **269 Mrd. €** |
| G2 Investitionen/Jahr | 119,7 / 13,6 | **122,2 / 13,8** |

**Optionen, nicht in v2 enthalten:**
- 6 GW strategische Reserve: +2,4–3,0 Mrd. €, +0,1 Mrd. €/a.
- Netzkosten 25–28 Mrd. € statt 16: +0,8 Mrd. €/a.
- 15–30 Wetterjahre: keine Kosten, aber Robustheit.
- V2G: 4 GW / 30 GWh zusätzlich, kein CAPEX im Modell.

**Damit bleibt die Kernaussage:** 23 TWh Winterlücke, 87 % Selbstversorgung,
~14 Mrd. €/a — und mit Reserve/Netz eher 15 Mrd. €/a, immer noch weit unter
317 Mrd. € Importe beim Weiter-so.

---

## 6. Was jetzt im Repo geändert ist

- `modell.py`: Elektrolyse-CAPEX auf elektrische Leistung; Hydro-VLS 3.400.
- `ergebnisse.md/csv`, `varianten.csv`: neue Kosten 146,2/13,9.
- `02_Plan-2040.md`: 3,9 GW Elektrolyse, 14,1 GW Hydro, 3.400 VLS.
- `04_Finanzierung.md`: Elektrolyse 3,6, Hydro 4,0, Summe 146,2, 11,35+2,6.
- `05_Risiken.md`: neue Sensitivitätskosten.
- `06_Verteidigung.md`, `README.md`, G1-README, G2-README, Scorecard:
  neue Kopfzahlen.
- `pitch-gruppe-1.md`, `05_Praesentation/*`: neue Zahlen (Deck/PDF).
- `KOPIERVORLAGE`: neue Zahlen + Review-Abschnitt.

Offen: B1-Reserve in die **Basis** rechnen (statt Option), 15–30 Wetterjahre,
COP(T), Hydro-Klimasensitivität, Netzkosten-Sensitivität, V2G-Dispatch.
