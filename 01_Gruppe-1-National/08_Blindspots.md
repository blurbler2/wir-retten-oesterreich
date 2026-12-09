# 08 Blindspots — was im Plan fehlt

**Kurzantwort:** Ja, der Input ist relevant. Sechs Punkte ändern den Plan oder
seine Bewertung, drei bestätigen ihn, einer ist eine Präzisierung. Die
wichtigsten neuen Blindspots sind **Ansteuerbarkeit/Cybersicherheit**,
**Zeithorizonte**, **Suffizienz/graue Energie**, **Biogas**, **Speicher-
Bilanzierung** und **Klimaanpassung**. Der Klimarat ist nicht nur Referenz,
sondern auch eine **Umsetzungs-Anklage**.

---

## 1. Ansteuerbarkeit: Das Regal ist leer

**Der Punkt:** „Niemand kann ins Regal greifen und das Ansteuersystem für
Photovoltaik herausnehmen.“ Das ist richtig – und es ist der größte
technische Blindspot des Plans.

### Warum das ein Problem ist

Der Plan hat **36 GW PV, 10 GW Batterien, 1,3 Mio. Wärmepumpen, 3 Mio.
E-Autos**. Das sind Millionen von Geräten, die alle:

- fernsteuerbar (Curtailment, Leistungsbegrenzung),
- beobachtbar (Ist-Leistung, Zustand, Fehler),
- netzdienlich (Blindleistung, Spannungsbeitrag, Rampen),
- sicher (Firmware, Authentifizierung, keine Default-Passwörter),
- interoperabel (ein Protokoll, ein Aggregator, ein Marktprozess)

sein müssen. Heute ist das **nicht** der Fall:

| Gerät | Status 2025 | Was fehlt |
|---|---|---|
| Dach-PV < 1 MW | oft nicht sichtbar für den Netzbetreiber | Telemetrie, Fernsteuerung, Zertifizierung |
| Batteriespeicher | Insellösungen, proprietàr | offene Protokolle, Aggregation |
| Wärmepumpe | meist nicht steuerbar | §14a-ähnliche Regelung, Smart-Meter-Gateway |
| E-Auto | Wallbox ja/nein, kein Netzsignal | ISO 15118, V2G, Tarifanreize |
| Aggregator | wenige Anbieter, kein Standard | Interoperabilität, Haftung, Cybersecurity |

**Der Iberien-Bericht ist der Beweis:** Kleine PV-Anlagen unter 1 MW waren für
den TSO **nicht sichtbar**; die Kommission musste Hersteller befragen, um zu
verstehen, was abgeschaltet wurde. Ein Netz mit 80 % Invertern und ohne
Observability ist ein Blindflug.

### Warum „zentral“ gefährlich ist

Ein zentraler Aggregator, der GW-Leistung steuert, ist ein **hochwertiges
Angriffsziel**. Ein kompromittiertes Steuersystem kann:

- Erzeugung gleichzeitig abschalten (künstliche Knappheit),
- Verbrauch gleichzeitig einschalten (Überlast),
- Preise manipulieren,
- Vertrauen zerstören.

**Architekturprinzip:** *zentral koordinieren, lokal regeln, ausfallsicher
defaulten.* Kein Single Point of Failure; bei Kommunikationsverlust muss jedes
Gerät in einen sicheren lokalen Modus fallen (spannungsgeführt, frequenzgeführt,
leistungsbegrenzt). Security-by-design, NIS2, Sektor-CERT, signierte Firmware,
Zero-Trust-Segmentierung, Penetrationstests, Lieferkettenprüfung.

### Was in den Plan muss

| Maßnahme | Ziel | Akteur |
|---|---|---|
| Zertifizierte Steuerbox (Standard) | 1 Mio. Geräte ansteuerbar bis 2030 | BMWET, E-Control, Industrie |
| Telemetrie für PV > 10 kW | Sichtbarkeit, Prognose | Netzbetreiber |
| Offenes Aggregator-Protokoll | Wettbewerb, keine Lock-ins | Regulator |
| Security-Baseline (IEC 62443/NIS2) | Angriffe erschweren | BSI/E-Control |
| Grid-forming-Pflicht | Stabilität | TOR/NC RfG |
| Jährliche Cyber-Übung | Reaktion | APG, Sektor-CERT |

**Industriepolitische Chance:** Wer die Steuerbox, den Aggregator und die
Cybersecurity für Millionen Geräte baut, hat ein Geschäft. Österreich hat
Fronius, Siemens, AT&S, Forschung – das ist ein **Exportprodukt**, kein
Cost-Center.

**Aufwand:** 2–3 Mrd. € für Steuerboxen, Telemetrie, IT-Sicherheit und
Marktprozesse; im 146-Mrd.-€-Rahmen ist das eine Rundungsdifferenz – aber
ohne es funktioniert der Rest nicht.

---

## 2. Zeithorizonte: 2030 ist die echte Deadline

**Der Punkt:** „Schaffen wir das schnell genug?“ Der Plan hat einen Zeitplan,
aber keine **Geschwindigkeitsrechnung**. Die ist unbequem.

### Was jährlich passieren muss

| Technologie | 2025 | 2030 | 2050 | 2026–2030 | 2030–2050 | historisch |
|---|---:|---:|---:|---:|---:|---:|
| PV | ~8 GW | 20 GW | 36 GW | **+2,0 GW/a** | +0,8 GW/a | ~1,5–2 GW/a |
| Wind | ~4 GW | 8 GW | 12 GW | **+0,7 GW/a** | +0,2 GW/a | ~0,2–0,3 GW/a |
| Wärmepumpen | ~0,3 Mio. | 0,6 Mio. | 1,3 Mio. | **+60.000/a** | +35.000/a | ~30.000/a |
| Elektrolyse | <0,1 GW | 0,8 GW | 3,9 GW | +0,14 GW/a | +0,09 GW/a | – |
| Netz | – | +8 Mrd. € | +16 Mrd. € | **+1,6 Mrd. €/a** | +0,4 Mrd. €/a | – |

**Lesart:**

- PV ist **machbar** (historisch ähnlich hoch), aber nur mit Dach-Pflicht,
  Förderung und Installateuren.
- Wind muss **2–3× schneller** werden als historisch – das ist der Engpass.
- Wärmepumpen müssen **doppelt so schnell** – Handwerk, Vorlauftemperatur,
  Mietrecht.
- Netze brauchen **10–15 Jahre**; wer 2035 will, muss 2026 bauen.
- Elektrolyse ist **kein Engpass** (klein), aber H₂-Importverträge brauchen
  Vorlauf.

### Der kritische Pfad

```
Netz-/Verfahrensrecht  ──>  Wind-/PV-Zubau  ──>  Elektrifizierung
        (10–15 J.)              (2–4 J.)            (10–20 J.)
```

**Nicht der Stahl, nicht das Modul, nicht das Geld** ist der Engpass, sondern:
1. **Genehmigungen** (Wind 3–5 Jahre, Netz 10–15),
2. **Fachkräfte** (Elektriker, Planer, Monteure),
3. **Netzanschluss** (Queue, Trafo, Leitungen),
4. **Lieferzeiten** (Transformatoren, Kabel, Wärmepumpen),
5. **Akzeptanz** (Einsprüche, Volksbefragungen).

### Was 5 Jahre Verzögerung kosten

- **Kumulative Emissionen:** Ein Jahr Verzögerung bei ~40 Mt Restemissionen
  (heutiger Mix) kostet **~40 Mt CO₂**; fünf Jahre **~200 Mt**. Das ist mehr
  als das gesamte österreichische Budget für 1,5 °C (bei 0,12 % Weltanteil
  und 300–500 Gt global: **~0,4–0,6 Gt**; Österreich emittiert heute
  ~68 Mt/a, also ist das Budget in **6–9 Jahren** aufgebraucht).
- **Winterlücke:** Ein schwaches Jahr erhöht sie um 8 TWh; fünf Jahre
  Verzögerung beim Wind um ~10–15 TWh.
- **Kosten:** +1–2 Mrd. €/a, weil Importe und CO₂-Preis steigen.

**Die ehrliche Antwort:** 2050 ist nicht der schwierige Horizont – **2030
ist es**. Wenn die 2030er-Meilensteine scheitern, ist 2040 nicht „etwas
später“, sondern **unerreichbar**.

---

## 3. Suffizienz: Das Auto, das ich nicht baue, emittiert nicht

**Der Punkt:** „Wo können wir sparen? Hier auch Ressourcen – z. B. Auto, das
ich nicht baue, kann nicht emittieren.“ Das ist die **graue Energie**, und sie
fehlt im Plan.

### Graue Emissionen (Größenordnung)

| Gut | Graue Emissionen | Quelle/Logik |
|---|---:|---|
| Pkw (Verbrenner) | **5–7 t CO₂e** | Produktion, Stahl, Kunststoff |
| Pkw (Elektro, 60 kWh) | **8–12 t CO₂e** | Batterie, mehr Material |
| Kleiner E-Pkw (40 kWh) | **6–8 t CO₂e** | 3–4 t weniger Batterie |
| Gebäude-Neubau | **300–500 kg CO₂e/m²** | Beton, Stahl, Dämmung |
| Sanierung | **50–150 kg CO₂e/m²** | Fenster, Dämmung, Technik |
| 1 km Straße | **~1.000–2.000 t CO₂e** | Asphalt, Erdbau |

**Die Rechnung für G1:**

- 5,29 → 3,0 Mio. Pkw = **2,3 Mio. Autos weniger**. Bei 6 t/Auto sind das
  **~14 Mt CO₂e** einmalig – zusätzlich zu den 1,4 Mt/Jahr aus dem Betrieb.
- 2,3 Mio. × 1,5 t Material = **3,4 Mt Material** weniger (Stahl, Alu,
  Kunststoff, Glas).
- Kleinere Batterien (60 → 40 kWh) sparen **3–4 t CO₂e** pro Auto.
- Sanierung statt Abriss/Neubau spart **50–70 %** der grauen Energie.

**Konsequenz für die Bilanz:** Die 9,6 Mt im Modell sind **Betrieb +
Prozesse**, nicht **Lifecycle**. Ein ehrlicher Plan sagt: „Netto null 2050“
bedeutet auch, die graue Energie zu bilanzieren. Sonst verschieben wir
Emissionen in die Produktion und nennen es Klimaschutz.

### Suffizienz-Hierarchie

1. **Vermeiden:** kein Auto, kein Neubau, kein Flug, keine Verschwendung.
2. **Verlagern:** Öffi, Rad, Bahn, Sharing.
3. **Verbessern:** Effizienz, Wärmepumpe, LED.
4. **Ersetzen:** erneuerbar, recycelt, reparierbar.

**Nicht „Verzicht“ als Moral, sondern als Ressourcenlogik:** Jede Tonne Stahl,
die nicht produziert wird, braucht keine Energie, kein Erz, kein CO₂. Das ist
die billigste Dekarbonisierung – und die einzige, die ohne neue Infrastruktur
sofort wirkt.

**Was in den Plan muss:** Reparierbarkeit, Recyclingquoten, Batteriegrößen,
Carsharing, Leerstandsnutzung, Umbau statt Neubau, Materialpässe. Ein
**Suffizienz-Ziel** (z. B. −20 % Materialfußabdruck bis 2040) fehlt bisher.

---

## 4. Biogas: Deine 20 TWh sind plausibel – aber nicht als Strom

**Der Punkt:** „Biogas-Potenzial in Österreich ~20 TWh, wir nutzen 1/3.“
Das ist **teilweise richtig**, aber die Einheit entscheidet.

### Was die Daten sagen (UBA 2023, Biomasseverband 2025)

| Größe | Wert |
|---|---:|
| Biomethan, theoretisch-technisches Potenzial | **14,4 TWh** |
| Biomethan, realisierbares Potenzial | **10,7 TWh** |
| davon 2030 realisierbar | **6,8 TWh** |
| davon 2040 realisierbar | **10,0 TWh** |
| heutige Biogasanlagen | 270 Anlagen, 83 MW |
| Strom aus Biogas 2024 | **0,52 TWh** |
| Wärme aus Biogas 2024 | 0,43 TWh |
| Biomethan ins Netz 2024 | 0,15 TWh |

**Einordnung:**

- **20 TWh als Primärenergie** (Biogas roh, inkl. Wärme) sind plausibel –
  das ist die Größenordnung des gesamten Bioenergie-Reststoffpotenzials.
- **20 TWh als Strom** wären ~50 TWh Primärenergie; das ist **nicht** durch
  die UBA-Potenziale gedeckt. Als Strom sind realisierbar **~4 TWh**
  (10 TWh Biomethan × 40 % el).
- Die aktuelle Nutzung ist ~**1/20** des Strompotenzials, nicht 1/3. Deine
  „1/3“-Zahl bezieht sich wahrscheinlich auf ein anderes Aggregat
  (Primärenergie, inkl. Wärme).

### Was Biogas wirklich kann

| Variante | Winterlücke | Stromimport netto | Jahreskosten |
|---|---:|---:|---:|
| G1 Basis | 23,0 TWh | 10,2 TWh | 13,9 Mrd. €/a |
| **+4 TWh Biogas-CHP** | **21,0 TWh** | **6,2 TWh** | 13,9 Mrd. €/a |
| PV nur 31 TWh | 25,0 | 17,2 | 14,2 |
| Wind nur 24 TWh | 25,5 | 14,2 | 14,1 |
| PV 31 + Wind 24 | 27,8 | 21,2 | 14,5 |

**Lesart:** 4 TWh zusätzlicher Biogas-Strom senken den **Nettoimport um 4 TWh**
und die Winterlücke um 2 TWh – weil die Anlage auch im Sommer läuft und dann
den Überschuss erhöht. Das ist **kein Silberbullet**, aber ein
**dispatchbarer Winterbaustein**, der die Importabhängigkeit spürbar senkt.
Kosten: +0,1 Mrd. €/a (Biogas 100 €/MWh vs. Import 90 €/MWh) – fast neutral.

**Nachhaltigkeitsgrenzen:** Reststoffe und Gülle zuerst, keine Energiepflanzen
auf Ackerflächen, Methanleckagen vermeiden, Nährstoffkreislauf erhalten,
Konkurrenz zu Holz und Nahrung. Biogas ist **knapp**, nicht „grün beliebig“.

---

## 5. Pumpspeicher: kein „ökologisches Massaker“, aber ein Bilanzproblem

**Der Punkt:** Die APG-Transparenz zeigt scheinbar gleichzeitig
Pumpspeicherung und -erzeugung. Das wirkt wie ein Massaker. Technisch ist es
erklärbar – und trotzdem ein Problem.

### Warum beides gleichzeitig auftaucht

1. **Verschiedene Anlagen:** Ein Pumpspeicher kann pumpen, während ein anderes
   Speicherkraftwerk im selben Netz erzeugt. Die Statistik summiert beides.
2. **Verschiedene Aggregate:** „Speicherkraftwerke“ (natürlicher Zufluss) und
   „Pumpspeicher“ (Pumpen) sind unterschiedliche Kategorien.
3. **Fahrplan vs. Physik:** Die APG-Transparenz zeigt teils Fahrpläne und
   Handelsflüsse, nicht den physikalischen Fluss.
4. **Grenzüberschreitung:** Import und Export können gleichzeitig in
   verschiedenen Grenzabschnitten fließen.
5. **Verluste:** Pumpen ist **Verbrauch**, Erzeugen ist **Erzeugung**; netto
   bleibt weniger übrig.

### Die Physik

- Wirkungsgrad Pump→Turbine: **75–80 %**. 1 TWh hinein = 0,75–0,8 TWh heraus.
- Wenn der Pumpstrom 400 g CO₂/kWh hat, hat der Speicherstrom
  **500–533 g/kWh** – Speicher ist kein CO₂-Filter.
- Wenn der Pumpstrom 100 g/kWh hat, sind es 125–133 g/kWh.
- Speicher verschiebt Energie, erzeugt sie nicht.

**Wann es ein „Massaker“ ist:** Wenn Pumpstrom als „grün“ deklariert wird,
obwohl er fossil erzeugt wurde; wenn Förderung pro kWh fließt, ohne
CO₂-Kriterium; wenn Speicherverluste in der Bilanz als Erzeugung auftauchen.

**Was in den Plan muss:** Stundenweise CO₂-Bilanzierung, keine
Speicherförderung ohne Kohlenstoffkriterium, Speicher für Systemdienstleistungen
(Regelenergie, Trägheit, Spannung) vergüten – nicht für „Energievermehrung“.
Und: Speicher ist **kein** Ersatz für Erzeugung.

---

## 6. Klimaanpassung: Der Plan ist mitigation-only

**Der Punkt:** Die Klimakrise ist in Österreich angekommen. Der Plan sagt
fast nichts über Anpassung.

### Die Zahlen (AAR2, 2025)

- Österreich ist bereits **~3,1 °C über vorindustriell** – mehr als doppelt so
  stark wie der globale Durchschnitt.
- Klimaschäden heute: **~2 Mrd. €/a**; ohne Gegenmaßnahmen bis Mitte des
  Jahrhunderts **bis ~10 Mrd. €/a**.
- Risiken: Hitzesterblichkeit, Starkregen/Hochwasser, Muren, Permafrost,
  Gletscherschwund, Schneesicherheit, Dürre, Waldbrand, Ernteausfälle.

### Was fehlt

| Bereich | Maßnahme | Kosten |
|---|---|---:|
| Städte | Begrünung, Entsiegelung, Schatten, Trinkbrunnen | 1 Mrd. €/a |
| Wasser | Rückhaltebecken, Renaturierung, Schwammstadt | 0,5 Mrd. €/a |
| Wald | Mischwald, Schutzwald, Brandmanagement | 0,3 Mrd. €/a |
| Gesundheit | Hitzeschutzpläne, kühle Räume, Frühwarnung | 0,2 Mrd. €/a |
| Landwirtschaft | Sorten, Bewässerung, Bodenschutz | 0,3 Mrd. €/a |
| **Summe** | | **~2,3 Mrd. €/a** |

**Das ist nicht im 146-Mrd.-€-Mitigationsbudget.** Es kommt **zusätzlich** –
und es ist billiger als die Schäden (2 → 10 Mrd. €/a).

**Die politische Konsequenz:** Klimaanpassung ist keine Konkurrenz zur
Energiewende, sondern ihre Versicherung. Wer nur mitigation rechnet, rechnet
sich schön.

---

## 7. Klimarat: Die Umsetzung ist der Skandal

**Der Punkt:** Der Klimarat hat 93 Empfehlungen vorgelegt; umgesetzt ist fast
nichts. Das ist der politische Blindspot des Plans.

### Was nicht umgesetzt ist (Klimadashboard, 2026)

| Empfehlung | Status |
|---|---|
| Grundrecht auf Klimaschutz | **gescheitert** (Zweidrittelmehrheit) |
| Bodenschutz/Flächenwidmung regional | **nicht umgesetzt** |
| Mobilitätsgarantie, autofreier Tag | **nicht beschlossen** |
| Verbrenner-Neuzulassungsstopp 2027 | **nicht beschlossen** |
| Dieselprivileg/Pendlerpauschale abbauen | **nicht umgesetzt** |
| 90/50/30 | **nicht umgesetzt** |
| Kerosinsteuer | **nicht umgesetzt** |
| Parkraum/City-Maut | punktuell |

**Was das für den Plan bedeutet:**

1. Die **technische** Machbarkeit ist nicht der Engpass – die **politische
   Umsetzung** ist es.
2. Ein Plan, der nur Technik beschreibt, ist unvollständig. Er braucht
   **Verbündete, Verfahren und ein Monitoring**.
3. Das **Grundrecht auf Klimaschutz** und **Bodenschutz** sind
   Verfassungsfragen, nicht Ressortfragen. Sie gehören in die Verteidigung.

**Was in den Plan muss:** Klimaschutzgesetz mit Zielpfad, unabhängiges
Monitoring, Klimarat-Jahresbericht, Gemeinde-Beteiligung, Bodenschutz-Ziel
(≤ 2,5 ha/Tag), Verfassungsrecht als langfristige Option.

---

## 8. Was davon schon im Plan war – und was nicht

| Punkt | Status im Plan | Änderung |
|---|---|---|
| Ansteuerbarkeit/Cyber | **fehlte** | neues Kapitel, Maßnahme 13 |
| Zeithorizonte | Zeitplan, aber keine Raten | neue Speed-Tabelle |
| Suffizienz/graue Energie | **fehlte** | neues Kapitel, CO₂-Grenze |
| Biogas | 5 TWh Biomasse, zu pauschal | Variante + Potenzialcheck |
| Pumpspeicher-Bilanz | **fehlte** | neues Kapitel |
| Klimaanpassung | **fehlte** | neues Kapitel, +2,3 Mrd. €/a |
| Klimarat-Umsetzung | Referenz, aber keine Politikanalyse | neues Kapitel |
| Netz/Fläche | vorhanden | bestätigt |
| H₂/Industrie | vorhanden | bestätigt |
| Soziale Frage | vorhanden | bestätigt |

---

## 9. Stundensimulation: Die Leistung fehlt

Die stündliche Simulation mit ERA5-Wetter 2024 (Kapitel
`10_Stundensimulation.md`) bestätigt die **Energie**, aber nicht die
**Leistung**:

| Fall | Lastabwurf | Stunden | Spitze |
|---|---:|---:|---:|
| 9 GW Import + 1,5 TWh H₂ | **3,4 TWh** | 1.007 | 9,3 GW |
| 15 GW Import | **0,16 TWh** | 144 | 3,3 GW |
| 3 TWh H₂, 9 GW | 3,07 TWh | 918 | 9,3 GW |
| 15 GW + 3 TWh H₂ | 0,15 TWh | 128 | 3,3 GW |
| 14-Tage-Stress, 9 GW | **4,8 TWh** | 1.169 | 13,6 GW |
| 14-Tage-Stress, 2 GW | **17,0 TWh** | 2.337 | 20,6 GW |
| 3 GW DR, 24 GWh | 3,38 TWh | 1.003 | 9,3 GW |
| 3 GW DR, 100 GWh | 3,37 TWh | 1.003 | 9,3 GW |

**Die Korrektur:** 9 GW Import sind zu wenig. Der Plan braucht **12–15 GW**,
**3 TWh H₂** und **3 GW Demand Response**. DR ist **Peak-Shaving**, kein
Ersatz: 3 GW/24 GWh verschieben nur 0,15 TWh, weil in der Dunkelflaute kein
Überschuss zum Verschieben da ist. Eine europaweite 14-Tage-Dunkelflaute ist
der echte Stress – dann helfen Importe nicht.

---

## 10. Die sechs Sätze für die Verteidigung

1. **„Das Regal ist leer.“** 36 GW PV brauchen eine Steuer- und
   Kommunikationsschicht, die es heute nicht massentauglich gibt. Das ist
   kein Grund, es nicht zu bauen – aber ein Grund, es **jetzt** zu
   standardisieren.
2. **„2030 ist die Deadline, nicht 2050.“** Die Raten sind machbar, aber
   Wind und Wärmepumpen müssen 2–3× schneller werden.
3. **„Das Auto, das wir nicht bauen, emittiert nicht.“** 2,3 Mio. weniger
   Pkw sparen ~14 Mt graue Emissionen – zusätzlich zum Betrieb.
4. **„Biogas ist ein Baustein, kein Wunder.“** 4 TWh Strom senken den
   Nettoimport um 4 TWh; 20 TWh Strom sind nicht gedeckt.
5. **„Anpassung ist die Versicherung.“** 2 Mrd. €/a Schäden heute, bis
   10 Mrd. €/a drohen; 2,3 Mrd. €/a Anpassung sind billiger.
6. **„Die Jahresbilanz lügt über die Leistung.“** 9 GW Import decken die
   Energie, aber nicht die Spitze: 3,4 TWh Lastabwurf. 15 GW oder 3 TWh H₂
   plus Demand Response sind nötig.

---

## 11. Was bereits eingebaut ist

- [x] Maßnahme 13: **Steuerbarkeit, Observability, Cybersecurity** (2–3 Mrd. €).
- [x] Maßnahme 14: **Suffizienz, Reparierbarkeit, graue Energie** (Ziel −20 % Material).
- [x] Kapitel **Klimaanpassung** mit 2,3 Mrd. €/a und Indikatoren.
- [x] **Speed-Check** als eigene Folie (2030-Raten vs. historisch).
- [x] **Biogas-Variante** als Winterreserve (4 TWh) und Potenzialgrenze.
- [x] **Speicher-Bilanz** (Stunden-CO₂, keine Förderung ohne Kriterium).
- [x] **Klimarat-Monitoring** und Verfassungs-/Bodenschutz-Forderung.
- [x] **CO₂-Grenze** im Modell klarstellen: Betrieb + Prozess, nicht Lifecycle.
- [x] **Stündliche Dunkelflaute-Simulation** mit ERA5-Wetter 2024.

Offen bleibt: **Nachfrageflexibilität** (2–3 GW) als eigener Dispatch-Block,
**stündliche CO₂-Bilanz** des Speichers und ein **europäisches
Korrelationsszenario** (Dunkelflaute in mehreren Ländern gleichzeitig).
