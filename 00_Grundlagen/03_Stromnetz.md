# 03 Stromnetz und Versorgungssicherheit

## 1. Das System folgt dem Verbrauch – nicht der Erzeugung

Ein Stromnetz hat keine nennenswerte Speicherfähigkeit. Was in eine Leitung
fließt, muss im selben Moment woanders herausfließen. Deshalb ist das System
**verbrauchsgetrieben**:

1. Große Verbraucher melden Fahrpläne, kleine werden über synthetische
   Lastprofile und Messungen prognostiziert.
2. Die Prognose geht in die Beschaffung an der Börse (Day-ahead, Intraday).
3. Kraftwerke werden nach **Merit Order** eingesetzt: Grenzkosten aufsteigend,
   bis die Nachfrage gedeckt ist. Die teuerste noch benötigte Einheit setzt den
   Preis (Marginal Pricing).
4. Die Frequenz ist das Signal, ob Angebot und Nachfrage im Gleichgewicht sind.

**Frequenz:** 50,00 Hz in Kontinentaleuropa. Zu viel Erzeugung → Frequenz steigt;
zu wenig → sie sinkt. Die Netzkennlinie liegt bei etwa 15.000–20.000 MW/Hz.
Ein MW Über- oder Untererzeugung verschiebt die Frequenz um **ca. 0,067 mHz** –
verschwindend wenig, weil die rotierende Masse von 200–300 GW Kraftwerksleistung
dämpft. Genau deshalb braucht es Regelenergie, die kleine Abweichungen
ausgleicht, bevor sie groß werden.

### Die drei Regelreserven (Österreich)

| Reserve | Reaktionszeit | Produkt | Größe (AT) | Wer |
|---|---|---|---|---|
| **PRR** (FCR) | < 30 s | 30 min | ±65 MW | schnell regelbare Kraftwerke, Batterien |
| **SRR** (aFRR) | 5 min Rampe | 4 h | ±225 MW | Gas, Pumpspeicher, Lastmanagement |
| **TRR** (mFRR) | 5 min | 4 h | +235 / −195 MW | abrufbare Erzeugung/Last |

Europaweit werden bei 200 mHz Abweichung 3.000 MW PRR aktiviert. Die
Leistung wird **vorgehalten** und die tatsächlich erbrachte Arbeit separat
bezahlt. Deshalb ist „Regelenergie“ ein Markt für Verfügbarkeit, nicht für
Kilowattstunden.

**SCADA** (Supervisory Control and Data Acquisition) ist die Kommunikationsschicht
zwischen Netzleitstelle und Anlagen. Wenn ein Angriff oder ein Softwarefehler
diese Schicht trifft, hilft keine Physik – dann hilft nur Redundanz, Training und
ein Notfallplan.

### Die fünf Erzeugertypen

| Typ | Verhalten | Beispiele |
|---|---|---|
| Grundlast | läuft möglichst konstant | Laufwasser, KKW (nicht in AT) |
| Mittellast | folgt Tagesgang | Speicherwasser, Gas-GuD |
| Spitzenlast | wenige Stunden | Gasturbinen, Pumpspeicher |
| Volatil | produziert, wenn Dargebot da ist | Wind, PV |
| Flexibel | reagiert auf Preise/Signale | Batterien, Wärmepumpen, E-Autos, DSM |

Österreich hat viel Grundlast (Laufwasser) und viel volatilen Zubau. Die
Herausforderung ist nicht die Jahresmenge, sondern die **Residuallast**:
Nachfrage minus volatiles Dargebot. Sie ist im Winter hoch und im Sommer
teilweise negativ.

---

## 2. (n−1)-Prinzip und die Kosten eines Ausfalls

**Definition:** Bei Ausfall eines beliebigen Betriebsmittels (Leitung, Trafo,
Kraftwerk) darf nach Erreichen des stationären Zustands keine Grenzwertverletzung
bestehen bleiben.

Beispiel: Zwei Systeme mit je 50 % Last. Fällt eines aus, übernimmt das andere
100 % – zulässig. Bei je 75 % Last ergibt der Ausfall 150 % auf einem System –
**nicht zulässig**. Deshalb wird nicht bis 100 % belastet; die Reserve ist der
Preis für Sicherheit.

**Kosten eines Ausfalls (Österreich, Größenordnung):**

| Ebene | Schaden pro Stunde |
|---|---:|
| Übertragungsnetz 380 kV | ~40 Mio. €/h |
| Verteilernetz 110 kV | ~2 Mio. €/h |
| Verteilernetz 10–30 kV | ~16 Mio. €/h |
| Niederspannung 0,4 kV | ~2.400 €/h |

Ein flächendeckender Blackout ist kein „ein paar Stunden ohne Licht“-Ereignis:
Kühlketten, Kliniken, Wasseraufbereitung, Verkehr, Telekom, Bargeld, Heizung.
Deshalb ist Versorgungssicherheit kein Nischenthema, sondern die Versicherung
der gesamten Volkswirtschaft.

**SAIDI** (System Average Interruption Duration Index) misst die
Unterbrechungsdauer je Kunde. Österreich liegt im europäischen Spitzenfeld –
nicht weil die Netze billig sind, sondern weil sie rechtzeitig gebaut und
gewartet wurden.

---

## 3. Der Blackout auf der Iberischen Halbinsel (28. April 2025)

Der offizielle Abschlussbericht der europäischen Untersuchungskommission
(ENTSO-E, März 2026) ist die wichtigste Fallstudie für beide Gruppen:

- **Kein Erzeugungsmangel, kein Cyberangriff.** Auslöser war ein
  unkontrollierter, schneller **Spannungsanstieg** und der Verlust der
  Spannungskontrolle an einem Tag mit mehreren gleichzeitigen Phänomenen.
- **Kettenreaktion:** schnelle Wirkleistungsreduktionen und Abschaltungen von
  Erzeugern, darunter viele **inverterbasierte** Anlagen (PV, Batterien), führten
  zu Spannungsinstabilität und kaskadierenden Abschaltungen in Spanien.
- **Oszillationen:** Eine 0,63-Hz-Schwingung (lokal auf der Iberischen Halbinsel)
  konnte die 0,2-Hz-Inter-Area-Mode anregen; die Dämpfung war unzureichend.
- **Restoration:** Portugal bis 00:22, Spanien bis 04:00 des Folgetags.
- **Einstufung:** Scale-3-Ereignis, das schwerste in Europa seit 20 Jahren.

**Lehren für die Pläne:**

1. **Spannung ist nicht Frequenz.** Ein Netz kann die richtige Frequenz haben und
   trotzdem kollabieren, weil die Spannung wegläuft.
2. **Inverter müssen netzbildend können.** Grid-following-Wechselrichter liefern
   Wirkleistung, aber keine implizite Spannungs-/Trägheitsunterstützung. Ein Netz
   mit 80 % Invertern braucht explizite Regler, synthetische Trägheit und
   Blindleistung.
3. **Schutzsettings und Anforderungen müssen europaweit konsistent sein.**
   Unterschiedliche Abschaltkriterien beschleunigen eine Kaskade.
4. **Die Datenlage ist selbst ein Risiko.** Kleine PV-Anlagen < 1 MW waren für
   den Netzbetreiber nicht sichtbar; die Kommission musste Hersteller befragen.
5. **Resilienz ist kein Autarkie-Argument.** Die iberische Halbinsel war schlecht
   an Kontinentaleuropa gekoppelt; die Kopplung begrenzte den Schaden, aber die
   interne Spannungskontrolle fehlte. Beides – Kopplung und lokale
   Systemdienstleistungen – ist nötig.

> **Merksatz:** Ein Blackout ist selten „zu wenig Strom“. Er ist meist „falsche
> Spannung, falsche Dämpfung, falsche Schutzcharakteristik“ – und dann zu wenig
> Zeit.

---

## 4. Netzebenen und Physik in Österreich

| Ebene | Spannung | Funktion |
|---|---|---|
| Höchstspannung | 380 kV, 220 kV | Übertragung, Ring, Auslandskupplung |
| Hochspannung | 110 kV | regionale Verteilung, Industrie |
| Mittelspannung | 1–36 kV (typ. 20 kV) | Ortsnetze, Trafos |
| Niederspannung | 400 V / 230 V | Haushalte, Gewerbe |

**Drehstrom:** Drei Phasen mit 120° Versatz. Ein Haushalt hängt an einer Phase
und am Neutralleiter; ein Drehstromzähler saldiert die drei Phasen. Das ist
kaufmännisch praktisch, physikalisch aber kein Freibrief: Schieflast erzeugt
Neutralleiterströme und Spannungsverschiebungen.

**Unbundling:** Große Versorgungsunternehmen sind in Erzeugung, Netz und Vertrieb
getrennt (ownership oder legal unbundling). Österreich hat rund **120
Netzbetreiber** – historisch gewachsen, viele klein, wenige groß. Die Welser
sind der größte nicht vollständig entbundelte Player. Für die Energiewende ist
die Zersplitterung ein Problem: 120 Ansprechpartner für ein PV-Projekt, 120
Datenformate, 120 Tempo.

**Netzverluste** liegen bei rund 4–6 % der eingespeisten Energie. Sie sind
physikalisch unvermeidbar (Leitungswiderstand), aber durch Spannungsebene,
Querschnitt und dezentrale Erzeugung beeinflussbar.

---

## 5. Erzeugung, Eigenverbrauch und die „Stromsee“-Bilder

Die Vorlesung nutzt zwei Bilder:

- **Stromsee:** Erzeugung und Verbrauch als Wassermengen, die über ein Netz aus
  Rinnen verteilt werden. Der Pegel (Frequenz/Spannung) muss überall passen.
- **Strom als physikalisches System:** Er kümmert sich nicht um politische
  Grenzen, ignoriert Handelsverträge und folgt nur $I = U/R$. Deshalb kann ein
  österreichischer Handelspreis eine Leitung in Deutschland überlasten.

**Eigenverbrauch vs. Eigendeckung:**

- Eigenverbrauchsgrad = selbst verbrauchter PV-Strom / PV-Erzeugung.
- Eigendeckungsgrad = selbst verbrauchter PV-Strom / Haushaltsverbrauch.

Ein Haushalt mit 5 kWp, 5.000 kWh/a Erzeugung und 4.000 kWh/a Verbrauch, der
1.500 kWh direkt verbraucht: Eigenverbrauch 30 %, Eigendeckung 37,5 %. Die
restlichen 3.500 kWh werden eingespeist, die restlichen 2.500 kWh bezogen. Wer
Autarkie will, braucht Speicher – und der kostet mehr als der Netzbezug, solange
das Netz verfügbar ist. **Autarkie ist ein Hobby, Versorgungssicherheit ist ein
Systemprodukt.**

---

## 5b. Steuerbarkeit, Observability und Cyber

Ein Netz mit Millionen dezentraler Geräte braucht mehr als Kupfer:

- **Observability:** Der Netzbetreiber muss wissen, was einspeist und
  verbraucht. Kleine PV < 1 MW war beim Iberien-Blackout **unsichtbar** – die
  Kommission musste Hersteller befragen.
- **Controllability:** Curtailment, Blindleistung, Rampen, Zustand, Firmware.
  Ohne zertifizierte Steuerbox und offenes Protokoll bleibt jedes Gerät eine
  Insellösung.
- **Cybersecurity:** Ein zentraler Aggregator, der GW steuert, ist ein
  hochwertiges Ziel. NIS2, Sektor-CERT, IEC 62443, signierte Firmware,
  Zero-Trust-Segmentierung, Penetrationstests.
- **Architektur:** zentral koordinieren, lokal regeln, fail-safe defaulten.
  Bei Kommunikationsverlust muss jedes Gerät in einen sicheren lokalen Modus
  fallen.

**Merksatz:** Die Energiewende ist zu 50 % ein Software- und Sicherheitsprojekt.
Wer nur Module und Kabel zählt, hat die Hälfte nicht gebaut.

---

## 6. Versorgungssicherheit – die vier Dimensionen

1. **Kapazität:** Gibt es genug gesicherte Leistung in der Dunkelflaute?
2. **Energie:** Gibt es genug Primärenergie über das Jahr?
3. **Netz:** Kann die Leistung dorthin fließen, wo sie gebraucht wird?
4. **Systemdienstleistungen:** Spannung, Frequenz, Trägheit, Schwarzstart.

Österreich hat 2025 eine hohe Verfügbarkeit, aber eine **importlastige
Winterbilanz**. Die Gasspeicher sind voll, die Stromimportkapazität ist endlich,
die Netzengpässe sind real. Wer „Versorgungssicherheit“ sagt, muss alle vier
Dimensionen meinen – nicht nur die Jahresbilanz.

---

## 7. Was das für die Pläne bedeutet

- **G1** setzt auf heimische Erzeugung und Speicher, muss aber im Winter
  23 TWh importieren. Die kritische Größe ist die **Importkapazität** (12–15 GW; 9 GW → 3,4 TWh Lastabwurf).
  nicht die Jahresmenge.
- **G2** setzt auf europäische Arbeitsteilung und muss die **Verfügbarkeit** der
  Importe sichern (H₂, Strom, CO₂). Die kritische Größe ist die
  **Vertragskonzentration**, nicht die Menge.
- Beide brauchen **grid-forming**-Wechselrichter, synthetische Trägheit,
  Blindleistung und ein europäisch harmonisiertes Schutzregime.
- Beide brauchen eine **Dunkelflaute-Reserve**: Gasturbinen auf Biomethan/H₂,
  Pumpspeicher, Lastabwurf, Importe. Die Frage ist nur, wer sie bezahlt.

---

## Quellen

- Vorlesungsfolien „Das österreichische Stromnetz“ (Scheida, 2026), Folien 5,
  15–16, 25–37, 53–58.
- APG: Netzregelung, Markttransparenz. https://markt.apg.at/
- ENTSO-E (2026): *Grid Incident in Spain and Portugal on 28 April 2025 – Final
  Report.*
- E-Control: Netzverfügbarkeit, Benchmarking.
