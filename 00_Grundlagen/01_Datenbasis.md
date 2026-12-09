# 01 Datenbasis

Alle Zahlen, die in den beiden Plänen verwendet werden – mit Quelle und Jahr.
Wenn eine Zahl Modellannahme ist, steht das dabei. Die vollständige
Sektor-×-Träger-Matrix ist in `03_Modell/ergebnisse.csv` und im Modellskript.

---

## 1. Energiebilanz Österreich 2025

| Größe | Wert | Quelle |
|---|---:|---|
| Inländische Primärenergieerzeugung | 557,5 PJ | BMWET 2026, Abb. 3 |
| Importe | 979,7 PJ | ebd. |
| Exporte | 232,3 PJ | ebd. |
| Lagerveränderung | +49,8 PJ | ebd. |
| **Bruttoinlandsverbrauch** | **1.354,7 PJ** | ebd. |
| Nichtenergetischer Verbrauch | 77,5 PJ | ebd. |
| **Primärenergieverbrauch** | **1.277,2 PJ** | ebd. |
| Umwandlungseinsatz / -ausstoß | 871,7 / 794,0 PJ | ebd. |
| **Energetischer Endverbrauch** | **1.054,1 PJ = 292,8 TWh** | ebd. |
| davon Strom | 63,9 TWh | BMWET, Vorwort |
| Importabhängigkeit (Bruttoinlandsverbrauch) | 64 % | BMWET, Kap. 1 |
| Eigenversorgungsgrad | 41,2 % | BMWET, Kap. Versorgungssicherheit |
| Energieimporte 2025 | 12,7 Mrd. € | BMWET, Abb. 43 |
| Energieexporte 2025 | 4,9 Mrd. € | ebd. |
| Außenhandelsdefizit Energie | 7,8 Mrd. € (1,5 % BIP) | ebd. |
| Wertschöpfung Energieversorgung 2024 | 13,2 Mrd. € | BMWET, Abb. 1 |

**Umrechnung:** 1 TWh = 3,6 PJ; 1 PJ = 0,2778 TWh; 1 MWh = 3,6 GJ;
1 MW ein Jahr lang = 8,76 GWh.

---

## 2. Struktur des Endverbrauchs 2025

### Nach Sektoren (1.054,1 PJ)

| Sektor | PJ | TWh | Anteil |
|---|---:|---:|---:|
| Verkehr | 335,8 | 93,3 | 31,9 % |
| Private Haushalte | 309,7 | 86,0 | 29,4 % |
| Produzierender Bereich | 284,0 | 78,9 | 26,9 % |
| Dienstleistungen | 99,6 | 27,7 | 9,4 % |
| Landwirtschaft | 25,1 | 7,0 | 2,4 % |

### Nach Energieträgern (292,8 TWh)

| Träger | Anteil | TWh | Bemerkung |
|---|---:|---:|---|
| Öl | 33,2 % | 96,9 | fast vollständig Verkehr + Industrie |
| Gas | 17,3 % | 50,5 | Raumwärme, Industrie, KWK |
| Strom | 21,8 % | 63,6 | 90,1 % erneuerbar (2024) |
| Biomasse | 15,3 % | 44,7 | Haushalte, Industrie, Fernwärme |
| Fernwärme | 7,0 % | 20,4 | 56,9 % erneuerbar (2024) |
| Umgebungswärme | 3,3 % | 9,6 | Wärmepumpen, in Bilanz als Erneuerbare |
| Kohle | 1,0 % | 2,9 | Industrie (Hochofen, Kokerei) |
| Brennbare Abfälle | 1,4 % | 4,1 | Industrie, Fernwärme |

> Die gerundeten Prozentwerte ergeben 100,3 %. Das Modell normalisiert auf
> 292,81 TWh; dadurch ergeben sich in der Matrix z. B. 63,6 statt 63,9 TWh Strom.
> Die Abweichung ist Rundung, kein Datenfehler.

### Kalibrierte Matrix 2025 (TWh)

| Sektor | Öl | Gas | Kohle | Strom | Fernwärme | Biomasse | Abfälle | Umgebung |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Industrie | 5,4 | 26,9 | 2,9 | 23,8 | 2,2 | 13,6 | 4,1 | 0,0 |
| Verkehr | 83,8 | 1,4 | 0,0 | 3,8 | 0,0 | 4,2 | 0,0 | 0,0 |
| Haushalte | 3,6 | 18,2 | 0,0 | 20,3 | 9,4 | 24,8 | 0,0 | 9,6 |
| Dienstleistungen | 1,6 | 3,5 | 0,0 | 12,4 | 8,5 | 1,8 | 0,0 | 0,0 |
| Landwirtschaft | 2,5 | 0,4 | 0,0 | 3,3 | 0,3 | 0,4 | 0,0 | 0,0 |
| **Summe** | **96,9** | **50,5** | **2,9** | **63,6** | **20,4** | **44,7** | **4,1** | **9,6** |

Methode: Startschätzung aus der Energiebilanz, iteratives Proportionalfitting
(RAS) auf die offiziellen Zeilen- und Spaltensummen. Die Randsummen sind exakt;
die Zellwerte sind plausibilisierte Annahmen. Quelle der Randsummen: BMWET 2026.

---

## 3. Strom 2024/2025

| Größe | Wert |
|---|---:|
| Bruttostromerzeugung 2024 | 283,5 PJ = 78,8 TWh |
| Laufkraftwerke | 42,2 % (119,7 PJ) |
| Speicherkraftwerke | 15,8 % (44,8 PJ) |
| Wind | 11,8 % (33,3 PJ) |
| Photovoltaik | 10,3 % (29,3 PJ) |
| Biogene Energien | 5,9 % (16,8 PJ) |
| Erdgas | 9,6 % (27,1 PJ) |
| Öl / Kohlegase / Abfälle / Kohle | 0,9 / 2,5 / 1,0 / 0,0 % |
| Erneuerbare an der Erzeugung | 86,1 % (67,8 TWh) |
| Stromverbrauch 2024 (brutto) | 72,0 TWh |
| Erneuerbarer Strom am Verbrauch (RED II) | 90,1 % |
| Erneuerbarer Strom 2024 | 64.827 GWh |
| davon Wasserkraft | 43.545 GWh |
| Wind | 8.530 GWh |
| PV | 8.143 GWh |
| Biogen | 4.609 GWh |
| Installierte Wasserkraft | 4.496 MW Lauf + 8.238 MW Speicher |
| Installierte thermische Kraftwerke | 6.790 MW |
| Windkraft-Zubau | 2024 rund 1,5 TWh; Ende 2025 ca. 2.300 MW in Förderung |
| PV-Zubau 2025 | +20 % |

**Wichtig:** Die 90,1 % beziehen sich auf den *Verbrauch* und auf die
RED-II-Anrechnung (Wasserkraft netto ohne Pumpspeicherung, Wärmepumpen nur
teilweise). Die Erzeugungsstruktur (86,1 %) und der Endverbrauchsanteil Strom
(21,8 %) sind andere Bezugsgrößen. Wer sie vermischt, kommt auf falsche
„100 % erneuerbar“-Aussagen.

---

## 4. Ziele und Ausbau

| Ziel | Wert | Quelle |
|---|---:|---|
| EAG-Zubau erneuerbarer Strom bis 2030 | +27 TWh | BMWET, Kap. Erneuerbare |
| davon PV | +11 TWh | ebd. |
| davon Wind | +10 TWh | ebd. |
| davon Wasserkraft | +5 TWh | ebd. |
| davon Biomasse | +1 TWh | ebd. |
| Grüne Gase bis 2030 | 6,5 TWh | Regierungsprogramm 2025–2029 |
| Klimaneutralität Österreich (non-ETS) | 2040 | Regierungsprogramm |
| Klimaneutralität EU | 2050 | EU-Klimagesetz |
| THG-Reduktion EU 2030 | −55 % vs. 1990 | EU-Klimagesetz |
| Erneuerbare EU 2030 | 42,5 % (RED III) | RED III |
| Österreich THG 2023 | ca. 68 Mt CO₂e | Umweltbundesamt |

**Gas:** Speicherkapazität 100,279 TWh, Jahresverbrauch 2025 82,259 TWh.
Österreich kann also rechnerisch ein volles Jahr Gasverbrauch speichern – aber
nicht produzieren. Die Speicher sind ein europäischer Puffer, kein nationaler
Selbstversorgungsbeweis.

---

## 4b. Potenziale und Klimafolgen

| Größe | Wert | Quelle |
|---|---:|---|
| Erwärmung Österreich vs. vorindustriell | **~3,1 °C** | AAR2, 2025 |
| Klimaschäden heute | **~2 Mrd. €/a** | AAR2/Wiener Stadtwerke |
| Klimaschäden Mitte Jahrhundert (ohne Anpassung) | **~10 Mrd. €/a** | ebd. |
| PV, theoretisches Potenzial | 82 TWh | UBA dp185, 2023 |
| PV, realisierbar 2040 (Dach + Freifläche) | **~31 TWh** | UBA dp185 |
| Wind, realisierbar 2030 | 17,8–23,7 TWh | UBA dp185 |
| Biomethan, theoretisch | 14,4 TWh | UBA dp185 |
| Biomethan, realisierbar | 10,7 TWh | UBA dp185 |
| Biomethan 2030 / 2040 | 6,8 / 10,0 TWh | UBA dp185 |
| Biogas heute | 270 Anlagen, 83 MW, 0,52 TWh Strom | Biomasseverband 2025 |

**Einordnung:** Das eigene Szenario (38 TWh PV, 28 TWh Wind) liegt am **oberen
Rand** der UBA-Potenziale – machbar, aber nur mit beschleunigtem Ausbau und
Akzeptanz. Die 20-TWh-Biogas-Zahl ist als **Primärenergie** plausibel, als
Strom nicht.

---

## 5. Preise und Kosten (2025, Größenordnung)

| Größe | Wert | Quelle/Hinweis |
|---|---:|---|
| Großhandel Strom, Baseload | 60–100 €/MWh | Markt, stark schwankend |
| Haushaltsstrompreis | ca. 25–35 ct/kWh | E-Control |
| Erdgas Großhandel | 30–50 €/MWh | Markt |
| CO₂-Preis EU ETS | 60–90 €/t | Markt |
| Nationaler CO₂-Preis | 55 €/t (2025), steigend | österreichisches Modell |
| Benzin/Diesel | ca. 1,5–1,7 €/l | Markt |
| PV-Anlage Dach | 900–1.400 €/kWp | installiert, 2025 |
| Windrad onshore | 1,3–1,8 Mio. €/MW | installiert |
| Batteriespeicher | 250–400 €/kWh | 2025 |
| Elektrolyseur | 800–1.200 €/kW | 2025 |

Diese Preise gehen als Annahmen in das Modell; sie sind keine Prognose für 2050.
Das Modell rechnet real (ohne Inflation) und mit 5 % WACC.

---

## 6. Die Zahlen, die man kennen muss

- **292,8 TWh** Endenergie, **63,9 TWh** Strom → Strom ist nur **22 %**.
- **64 %** Importabhängigkeit, **12,7 Mrd. €** Importe, **7,8 Mrd. €** Defizit.
- **93,3 TWh** Verkehr, davon **83,8 TWh** Öl → der Verkehr ist das größte
  einzelne fossile Schloss.
- **50,5 TWh** Gas, davon **18,2 TWh** in Haushalten → Wärmepumpen + Sanierung
  ersetzen mehr Gas als jede neue Leitung.
- **44,7 TWh** Biomasse → nicht „grün“ per se; Verbrennung ist CO₂, nur der
  nachwachsende Kohlenstoff macht sie bilanziell erneuerbar.
- **9,6 TWh** Umgebungswärme → Wärmepumpen sind schon heute die größte
  „Erzeugung“ nach Wasserkraft und Biomasse, wenn man die Umweltwärme zählt.
- **100,3 TWh** Gasspeicher vs. **82,3 TWh** Jahresverbrauch → Speicher sind
  kein Ersatz für Erzeugung.

---

## 7. Was die Zahlen nicht sagen

1. **Jahresbilanzen verstecken den Winter.** Eine ausgeglichene Jahresbilanz kann
   eine 23-TWh-Lücke im Jänner haben. Deshalb rechnet das Modell monatlich.
2. **Durchschnittswerte verstecken Extremwochen.** Eine Dunkelflaute von 10 Tagen
   ist kein Monatsmittel. Die Sensitivität „schwaches Jahr“ ist eine Untergrenze
   der Unsicherheit.
3. **Endenergie ist nicht Nutzenergie.** Eine Wärmepumpe mit COP 3,5 liefert
   3,5 kWh Wärme pro kWh Strom. Endenergie sinkt, Nutzenergie bleibt – das ist
   kein Verzicht, sondern Physik.
4. **Importe sind nicht automatisch unsicher.** Ein europäischer Binnenmarkt mit
   vielen Anbietern ist etwas anderes als eine Pipeline aus einem Land. Die
   Unterscheidung „Menge“ vs. „Konzentration“ ist entscheidend.
5. **CO₂ ist nicht Energie.** Eine Tonne vermiedenes CO₂ sagt nichts über
   Flächenverbrauch, Materialien, Lärm oder soziale Kosten. Deshalb die
   Scorecard in `04_Vergleich/scorecard.md`.

---

## Quellen

- BMWET (2026): *Energie in Österreich 2026. Zahlen, Daten, Fakten.*
  https://www.bmwet.gv.at/Services/Publikationen/publikationen-energie/zahlen.html
- Statistik Austria: Energiebilanz, Kfz-Bestand 2025.
- E-Control: Strom- und Gaspreise, Marktberichte.
- Umweltbundesamt: Treibhausgasinventar, NowCast Verkehr.
- APG: Markttransparenz, Regelreserve, Netzregelung.
  https://markt.apg.at/transparenz/
- ÖFEIM (2026): *Narrative zu Szenarien der Energietransformation.*
- ENTSO-E (2026): *Grid Incident in Spain and Portugal on 28 April 2025.*
