> **Hinweis:** Maßgeblich ist `annahmen.yaml`. Diese Datei ist die
> lesbare Dokumentation; bei Widerspruch gilt die YAML.

# Modellannahmen

Alle Annahmen, die in `modell.py` stecken – mit Begründung, Quelle und
Unsicherheit. Wer eine Zahl im Plan ändert, ändert sie hier und lässt das
Modell neu laufen.

**Grundsatz:** Das Modell ist ein **Plausibilitätscheck**, kein Optimierer.
Es prüft, ob die Mengen zusammenpassen, ob der Winter aufgeht und welche
Größenordnung Kosten entstehen. Es ersetzt kein stündliches Netzmodell.

---

## 1. Basisdaten und Kalibrierung

| Annahme | Wert | Quelle/Begründung |
|---|---:|---|
| Energetischer Endverbrauch 2025 | 292,81 TWh | BMWET 2026, Energiebilanz |
| Sektoranteile | Verkehr 31,9 %, Haushalte 29,4 %, Industrie 26,9 %, Dienstleistungen 9,4 %, Landwirtschaft 2,4 % | BMWET 2026 |
| Trägeranteile | Öl 33,2 %, Gas 17,3 %, Strom 21,8 %, Biomasse 15,3 %, Fernwärme 7,0 %, Umgebung 3,3 %, Kohle 1,0 %, Abfall 1,4 % | BMWET 2026 |
| Kalibrierung | RAS auf Zeilen-/Spaltensummen | Startmatrix aus Erfahrungswerten; Randsummen exakt |
| Stromverbrauch 2024 | 72,0 TWh | BMWET 2026 |
| Bruttostromerzeugung 2024 | 78,8 TWh | BMWET 2026 |
| Erneuerbarer Strom 2024 | 64,8 TWh (90,1 % des Verbrauchs) | BMWET 2026, RED II |

**Warum RAS?** Die Energiebilanz liefert Sektor- und Trägersummen, aber keine
vollständige Kreuztabelle in der Publikation. RAS ist ein transparentes
Verfahren, das die Randsummen exakt trifft und die Zellwerte plausibel verteilt.
Die Zellwerte sind **Schätzungen**, keine amtlichen Werte.

**Rundung:** Die Prozentwerte ergeben 100,3 %; das Modell normalisiert. Dadurch
weicht der Modell-Stromverbrauch (63,6 TWh) leicht von der amtlichen Zahl
(63,9 TWh) ab. Das ist Rundung, kein Fehler.

---

## 2. Szenario 2050 — Mengengerüst

### Endenergie nach Sektor (TWh)

| Sektor | G1 | G2 | Begründung |
|---|---:|---:|---|
| Industrie | 55,0 | 60,0 | Effizienz, Elektrifizierung, H₂; G2 mehr H₂/Gas |
| Verkehr | 38,0 | 40,0 | −30 % Pkw-km, E-Autos, Bahn; G2 mehr E-Fuels |
| Haushalte | 40,0 | 42,0 | Sanierung, Wärmepumpen; G2 etwas weniger Sanierung |
| Dienstleistungen | 18,0 | 19,0 | Effizienz, Wärmepumpen |
| Landwirtschaft | 6,5 | 6,5 | Elektrifizierung, Restdiesel |
| **Summe** | **157,5** | **167,5** | inkl. Umgebungswärme |
| Umgebungswärme | 22,0 | 20,0 | Wärmepumpen; in Bilanz erneuerbar |
| **bezahlt** | **135,5** | **147,5** | |

### Stromnachfrage

| Annahme | Wert | Begründung |
|---|---:|---|
| Direktstrom G1 | 110,5 TWh | Summe der Stromträger |
| Direktstrom G2 | 102,5 TWh | weniger Elektrifizierung, mehr Moleküle |
| Elektrolyse-Wirkungsgrad | 65 % | 50–55 kWh/kg H₂, LHV 33,3 kWh/kg |
| Netzverluste + Pumpspeicher | 5,5 % | 4–6 % Netzverluste, Pumpzyklus |
| H₂-Bedarf G1 | 11 TWh | Stahl 7, Chemie/Hochtemp 3, Reserve 1 |
| H₂-Bedarf G2 | 20 TWh | plus Kraftwerke, schwerer Verkehr |
| H₂ heimisch G1 | 9 TWh | 3,9 GW Elektrolyse (elektrisch), 3.500 h |
| H₂ heimisch G2 | 11 TWh | 3,1 GW Elektrolyse |
| H₂-Import G1 | 2 TWh | Versicherung |
| H₂-Import G2 | 9 TWh | europäischer Markt |

### Erzeugung 2050 (TWh)

| Technologie | G1 | G2 | Volllaststunden | Begründung |
|---|---:|---:|---:|---|
| Wasserkraft | 48,0 | 48,0 | 3.400 | Bestand 12,73 GW / 43,5 TWh = 3.417 h; +4,5 TWh |
| Wind | 28,0 | 24,0 | 2.300 | G1 maximal, G2 weniger Fläche |
| PV | 38,0 | 32,0 | 1.050 | G1 60 % Dach, 40 % Freifläche |
| Biomasse | 5,0 | 5,0 | 5.000 | Kaskade, Reststoffe |
| Abfälle | 1,0 | 1,0 | – | Kehricht, Industrie |
| Gas-CHP | 1,0 | – | – | Winterreserve |
| H₂-CHP | – | 3,0 | – | europäische H₂-Kraftwerke |
| **Summe** | **121,0** | **113,0** | | |

**Warum 2.300 h Wind?** Österreichische Onshore-Standorte liegen bei
2.000–2.500 h; 2.300 h ist ein guter Mix aus Binnenland und Osten.
**Warum 1.050 h PV?** Österreich liegt bei 900–1.100 kWh/kWp; 1.050 ist
ambitioniert, aber realistisch für gute Dächer.

---

## 3. Monatsbilanz

| Profil | Verlauf | Begründung |
|---|---|---|
| Nachfrage | Jänner 1,28, Juli 0,78 (normiert) | Heizlast, Kühlung, Urlaub |
| Laufwasser | April–Juli hoch, Winter niedrig | Schneeschmelze, Niederschlag |
| Wind | Winter hoch, Sommer niedrig | Westwindlage |
| PV | Sommer hoch, Winter niedrig | Sonnenstand |
| Speicherhydro | 30 % der Wasserkraft | 8,2 GW Speicherkraftwerke |
| nutzbarer Jahresspeicher | **3 TWh** | konservativ; AT hat wenige TWh |
| Lade-/Entladeleistung | 5 TWh/Monat | ~7 GW; Pumpspeicher + Reservoirs |
| Wirkungsgrad Speicher | 100 % (natürlicher Zufluss) | keine Pumpverluste für Zufluss |
| Iteration | 12 Jahre bis stationär | kein geschenkter Anfangsstand |

**Wichtige Vereinfachung:** Das Modell rechnet monatlich, nicht stündlich.
Eine Dunkelflaute von 10 Tagen wird nicht abgebildet. Deshalb die
Sensitivität „schwaches Wind-/PV-Jahr“ und der qualitative Dunkelflaute-Absatz
in `05_Risiken.md`.

**Warum 3 TWh Speicher?** Die Jahreserzeugung der Speicherkraftwerke beträgt
~12 TWh, die nutzbare Speicherenergie ist deutlich kleiner. 3 TWh ist eine
konservative Annahme; sie zu erhöhen würde die Winterlücke senken, aber die
Kosten erhöhen. Die Sensitivität zeigt die Richtung.

---

## 4. Kosten

| Parameter | Wert | Begründung |
|---|---:|---|
| WACC | 5 % real | öffentliche/regulierte Infrastruktur, Risikoaufschlag |
| PV CAPEX | 700 €/kWp | 2025: 900–1.400 €/kWp installiert; 2050 niedriger |
| PV O&M | 1,5 %/a | typisch |
| PV Lebensdauer | 30 Jahre | Modul + Unterbau |
| Wind CAPEX | 1.500 €/kW | 2025: 1.300–1.800 €/kW |
| Wind O&M | 2,0 %/a | typisch |
| Wind Lebensdauer | 25 Jahre | |
| Hydro CAPEX | 3.000 €/kW | Neubau/Repowering, inkl. Wasserbau; 3.400 VLS |
| Hydro Lebensdauer | 50 Jahre | |
| Batterie CAPEX | 320 €/kWh | 2025: 250–400 €/kWh |
| Batterie Lebensdauer | 15 Jahre | 4.000–6.000 Zyklen |
| Elektrolyse CAPEX | 900 €/kW | 2025: 800–1.200 €/kW |
| Elektrolyse Lebensdauer | 20 Jahre | |
| Netzausbau | 16 Mrd. € | 380 kV + 110 kV + Digitalisierung |
| Sanierung | 55 Mrd. € | 2 %/a, 1,3 Mio. Gebäude, 30–40 k€/Gebäude |
| Wärmepumpen | 14 Mrd. € | Mehrkosten gegenüber Kessel |
| Sonstiges | 8 Mrd. € | H₂-Speicher, Digitalisierung, Reserve |

**Preise 2050 (real):**

| Preis | Wert | Begründung |
|---|---:|---|
| Stromimport | 90 €/MWh | europäischer Großhandel, inkl. Netze |
| H₂-Import | 120 €/MWh (4 €/kg) | EU-H₂-Kosten, inkl. Transport |
| E-Fuels | 220 €/MWh | 2–3× H₂ |
| Gas | 45 €/MWh | fossil/biogen, inkl. CO₂ |
| Öl | 90 €/MWh | |
| CO₂ | 150 €/t | ETS 2050, Größenordnung |

**Was nicht enthalten ist:** O&M für Bestandsanlagen, Verteilnetz-Betrieb,
Steuern, Abgaben, Handelsmargen, Entschädigungen für Abregelung. Die
Jahreskosten sind **Transformationskosten**, nicht die gesamte Energierechnung.

---

## 5. Emissionen

| Annahme | Wert | Begründung |
|---|---:|---|
| Öl | 0,26 t CO₂/MWh | Verbrennung, ohne Vorkette |
| Gas | 0,20 t CO₂/MWh | | 
| Kohle | 0,34 t CO₂/MWh | |
| Abfall | 0,20 t CO₂/MWh | Annahme, biogen/fossil gemischt |
| Prozessemissionen | 3,0 Mt | Zement, Kalk, Chemie |
| Landwirtschaft | 4,5 Mt CO₂e | CH₄/N₂O |
| Abfall/Sonstiges | 0,7 Mt | Deponie |
| CCS G2 | −1,5 Mt | Zement, europäische Infrastruktur |
| CCS G1 | 0 | politische Setzung |

**Baseline-Check:** 2025 ergäben die Faktoren für Öl/Gas/Kohle ~37 Mt aus
Endverbrennung; plus Umwandlung, Nichtenergie, Prozesse, Landwirtschaft,
Abfall kommt man auf ~68 Mt – konsistent mit dem UBA-Inventar 2023. Das ist
eine Plausibilisierung, keine exakte Bilanz.

---

## 6. Sensitivitäten

| Fall | Annahme | Warum |
|---|---|---|
| Nachfrage +10 % | alle Endenergieträger ×1,1 | Rechenzentren, Industrie, Wärme |
| Schwaches Jahr | Wind/PV/Hydro ×0,85 | schlechtes Wetterjahr, Klimawandel |
| Kein H₂-Import | H₂-Import = 0, heimische Elektrolyse deckt | Lieferausfall, Geopolitik |

Die Kosten der Sensitivitäten halten die Kapitalkosten konstant und variieren
nur die Importkosten. Das isoliert das **Mengenrisiko** vom **Baurisiko**.

---

## 7. Was das Modell nicht kann

- **Stündliche Netzlastflüsse** – keine Engpässe, keine Spannung, keine
  Blindleistung.
- **Wetterjahre** – nur ein synthetisches Monatsprofil.
- **Marktpreise** – keine Merit-Order, keine Knappheitspreise.
- **Verhalten** – keine Akzeptanz, keine Rebound-Effekte.
- **Verteilung** – keine Haushaltsbudgets, keine soziale Differenzierung.
- **globale Lieferketten** – keine Materialbilanz, keine CO₂-Vorketten.

Für die Präsentation reicht das; für eine echte Systemplanung nicht. Das ist
die ehrliche Grenze.

---

## 8. Stundensimulation

| Annahme | Wert | Begründung |
|---|---:|---|
| Wetter | ERA5 2024, 9 Standorte | Open-Meteo Archive API |
| Auflösung | 8.784 h | Schaltjahr 2024 |
| PV | GHI × 0,85, 38 TWh / 36,2 GW | Performance Ratio, kalibriert |
| Wind | Leistungskurve 3–12–25 m/s, 28 TWh / 12,2 GW | generische Kurve, kalibriert |
| Wasser | 70 % Lauf / 30 % Speicher, 48 TWh | Saisonprofil |
| Last | 131,2 TWh, Peak ~25 GW | Temperatur + Tagesgang + Industrie + EV |
| Speicher | Hydro 3 TWh/6 GW, Batterie 40 GWh/10 GW, H₂ 1,5 TWh/2 GW | konservativ |
| Import | 9/15/2/0 GW | Szenarien |
| Demand Response | 3 GW, 24 GWh, 90 % | Peak-Shaving; kein Saisonspeicher |
| Dispatch | Must-run → Hydro → Batterie → H₂ → Import → Lastabwurf | keine Nachfrageflexibilität |

**Grenzen:** ein Wetterjahr, keine Netzengpässe, keine Intraday-Märkte, keine
Nachfrageflexibilität, keine Klimawandel-Effekte. Die Simulation ist ein
Stress-test, keine Prognose.

---

## 9. Reproduzieren

```bash
cd 03_Modell
python3 modell.py
python3 varianten.py
python3 stundensimulation.py
```

Erzeugt:
- `ergebnisse.csv` – Kennzahlen
- `ergebnisse.json` – inkl. Monatsbilanzen und Kosten
- `ergebnisse.md` – Tabellen für die Präsentation
- `sensitivitaet.csv`
- `monatsbilanz_G1.csv`, `monatsbilanz_G2.csv`
- `abbildungen/*.svg`, `*.png`

Voraussetzungen: Python 3.9+, `numpy`, `pandas`, `matplotlib`.
