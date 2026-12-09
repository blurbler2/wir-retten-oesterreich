# Projekt-Roadmap — vom Kursprojekt zum echten Projekt

Stand: 2026-12-09. Diese Datei ist der Umsetzungsplan **nach** der
Präsentation. Sie ersetzt keine Ausarbeitung; sie sagt, was als Nächstes
gebaut, geprüft und veröffentlicht wird.

## Ist-Stand (v2.2)

| Baustein | Status |
|---|---|
| Öffentliches Repo, Ausarbeitung, 21-Folien-Deck + PDF | **fertig** |
| Mengen-/Kostenmodell, Monats- und Stundensimulation | **fertig** |
| Review-Fixes C1–C5, Reserve, Sprachsweep | **fertig** |
| Flexible Elektrolyse (117,4 fix + 13,8 flexibel) | **fertig** |
| `annahmen.yaml`, CI, Tests, flexible Elektrolyse | **fertig** |
| 30-Jahre-ERA5, COP(T), Dashboard | **offen** |

**Eingefrorene Kernzahlen v2.2:** 23 TWh Winterlücke | 87 %
Selbstversorgung | **146,2 Mrd. €** Investition | **13,9 Mrd. €/a** |
**643 €/Person/a**. 6 GW Reserve sind bestehende, H₂-ready umgerüstete
Gasturbinen (in „Sonstiges“ enthalten); 12 GW Kuppel + 6 GW Reserve →
0 TWh Lastabwurf (Modell S).

**Wichtige Korrektur gegenüber dem ersten 90-Tage-Plan:** Die Summe ist
**146,2**, nicht 145,2 Mrd. €. Die Wasserkraft-Zeile ist **4,0 Mrd. €**
(48 TWh / 3.400 h × 3 Mio. €/MW), nicht 3,0. Die Elektrolyse ist 3,6 Mrd. €.

---

## Phase 0 — Repo-Basis (erledigt)

- [x] Git-Repo, öffentlich, Remote
- [x] Ausarbeitung + Deck + PDF
- [x] Modell und Stundensimulation reproduzierbar
- [x] Review-Korrekturen und Fehlerkultur dokumentiert
- [x] `.github/workflows/ci.yml` (Phase 1)

**DoD:** `git clone` + `make all` läuft auf einem fremden Rechner.

---

## Phase 1 — Bulletproof (W1–W2, ~16 h)

Ziel: Zahlenfehler strukturell unmöglich machen; jede Annahme hat eine Quelle.

- [x] **1.1 `annahmen.yaml`** als einzige Quelle für CAPEX, Lebensdauern,
      Erzeugung, Nachfrage, Speicher und Reserve. Modell liest daraus.
- [x] **1.2 CI** (`.github/workflows/ci.yml`): `check_konsistenz.py` +
      `pytest`; rot bei Summenfehlern (Issues #1/#2).
- [x] **1.3 Tests**:
      `test_energieerhaltung` (Erzeugung + Import + Lastabwurf ≈ Last +
      Export + Abregelung ±2 %), `test_basis_erfuellt_standard`
      (12 GW + 6 GW Reserve → LOLE ≤ 3 h), `test_elektrolyse_jahresziel`
      (13,8 TWh ±0,15).
- [x] **1.4 Textsweep in CI**: verbotene Formulierungen
      („gesicherte Importleistung“, „Import als Winterreserve“,
      „144 + 65“, „über 4 Monate“) und alte Zahlen („145,2“, „3,4 TWh“).
- [x] **1.5 Reserve dokumentieren**: 6 GW bestehende GT, Umrüstung ~0,5
      Mrd. € in „Sonstiges“, 3 TWh H₂/Biomethan; 12 GW + 6 GW → 0.
- [ ] **1.6 `git tag v2.2-final`** und `v2.2` im README verlinken.

**DoD:** CI grün, `make check` lokal grün, Tag gesetzt. (CI/checks und drei Tests erledigt; Tag folgt.)

---

## Phase 2 — Methodik (W3–W6, ~32 h)

- [x] **2.1 Mehrjahres-ERA5 (1995–2024)**: Cache als Parquet, Jahre als
      Parameter; Schaltjahre über `len(idx)`, nie 8.760 hartcodieren.
- [x] **2.2 COP(T) endogen**: Luft-WP, Carnot × 0,45, Heizstab < −18 °C;
      Auswertung `wp_spitze.csv` + Grafik „WP-Last vs. Temperatur“.
- [x] **2.3 30-Jahre-Adäquanz**: LOLE/EENS als Verteilung (Mittel, Median,
      p95, Worst Year); Boxplot mit 3-h-Linie; benötigte Reserve in
      GW-Schritten bis Standard in **allen** Jahren erfüllt.
- [x] **2.4 Hydro-Klimasensitivität**: −10 % (−4,8 TWh) als eigene Zeile;
      Dürrejahr-Szenario.
- [ ] **2.5 Dokumentation** `docs/modell_v3.md`; `git tag v3.0-adaequanz`.

**DoD:** `make sim-voll` reproduziert alle CSVs/PNGs; die Frage „wie viel
Reserve braucht Österreich 2050 wirklich?“ hat eine Verteilung, nicht nur
einen Punktwert.

---

## Phase 3 — Sichtbarkeit (W7–W8, ~16 h)

- [x] **3.1 Dashboard (GitHub Pages)**: Slider für PV, Wind, Kuppel, Reserve,
      H₂-Speicher, Wetterjahr; Live-Metriken Lastabwurf, LOLE, Nettoimport.
      Deploy auf Streamlit Community Cloud, Link ins README.
- [x] **3.2 Erklärtext** (max. 1.500 Wörter): „Warum Österreichs
      Energieproblem im Jänner liegt, nicht im Jahresmittel.“ Mit drei
      Grafiken und Dashboard-Link; Pitch an Standard/Klimadashboard.

**DoD:** Dashboard öffentlich, Text online, beides im README verlinkt.

---

## Phase 4 — Andocken (W9–W12, ~12 h + Wartezeit)

Genau eine Spur wählen:

- [~] **4A/4B vorbereitet**: Entscheidungs-Gate, Mail-Templates und
      Datencheckliste in `docs/andocken.md`; KEM-Pilot Römerland Carnuntum
      mit Pro-Kopf-Screening in `docs/kem-pilot-carnuntum.md`; Termin offen (extern).
- [ ] **4A Abschlussarbeit**: 30-Jahre-Adäquanz, COP(T) oder V2G;
      Betreuer:in + Praxispartner (Netzbetreiber, AIT, Energieversorger).
- [ ] **4B KEM-Region**: eine Gemeinde/Region runterskalieren
      (Einwohner, Heizstruktur, Dachflächen), Termin, konkrete Frage
      rechnen. Kein Verkauf, nur Analyse.

**DoD:** Ein zugesagter Termin (Betreuung oder Gemeinde).

---

## 90-Tage-Takt (8 h/Woche)

| Woche | Ergebnis |
|---|---|
| 1–2 | `annahmen.yaml`, CI, Tests, Tag v2.2-final |
| 3–4 | ERA5-Cache, COP(T), erste Mehrjahres-Auswertung |
| 5–6 | 30-Jahre-Lauf, Reserve-Verteilung, Hydro-Sensitivität, Tag v3.0 |
| 7–8 | Streamlit-Dashboard + Erklärtext |
| 9 | Entscheidung 4A/4B |
| 10–12 | Betreuungs- oder Gemeindetermin; Feedback einarbeiten |

**Stop-Regeln:** Eine Aufgabe >150 % der Schätzung → Scope halbieren, nicht
Zeit verdoppeln. Keine neuen Features nach v3.0. PyPSA ist Masterarbeits-
Scope, nicht 90-Tage-Scope.

**Neue Kern-Trias nach Phase 2:** LOLE ≤ 3 h in 30/30 Jahren |
X GW Reserve nötig | 146,2 Mrd. € vs. 317 Mrd. €.

---

## GitHub-Issues

Die offenen Punkte sind als Issues angelegt (Meilensteine Phase 1–4).
Regel: oberstes offenes Issue nehmen, DoD erfüllen, schließen, committen.
