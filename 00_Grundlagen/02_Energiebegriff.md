# 02 Energiebegriff, Einheiten und Wirkungsgrade

## 1. Was Energie ist – und was nicht

**Energie** ist die Fähigkeit eines Systems, Arbeit zu verrichten. Sie wird nicht
erzeugt und nicht verbraucht, sondern **umgewandelt**. Was wir „Energieverbrauch“
nennen, ist die Umwandlung von **Exergie** (nutzbarer, gerichteter Energie) in
**Anergie** (nicht mehr nutzbare, verteilte Wärme auf Umgebungstemperatur).

- **Exergie** = der Teil der Energie, der sich in jede andere Form umwandeln lässt
  (Strom, mechanische Arbeit, chemische Bindungsenergie).
- **Anergie** = der Teil, der nur noch Wärme auf Umgebungstemperatur ist.
- **Enthalpie** H = U + p·V; für offene Systeme die relevante Bilanzgröße.

Daraus folgt der erste Merksatz der Vorlesung: **Es gibt keine Energieerzeugung,
nur Energieumwandlung.** „Wir erzeugen Strom“ ist journalistisch, physikalisch
falsch. Wir wandeln Bewegungs-, Strahlungs- oder chemische Energie in elektrische
Energie um – und bezahlen dafür mit Anergie.

### Der zweite Hauptsatz und das Perpetuum Mobile

Wärme fließt freiwillig nur von warm nach kalt. Der **Carnot-Wirkungsgrad**

$$\eta_C = 1 - \frac{T_k}{T_w}$$

ist die Obergrenze jeder Wärmekraftmaschine zwischen warmer Quelle $T_w$ und
kalter Senke $T_k$ (in Kelvin). Für ein Kraftwerk mit 600 °C Dampf (873 K) und
30 °C Kühlung (303 K): $\eta_C = 1 - 303/873 = 65\,\%$. Real werden daraus 40–46 %,
weil Reibung, Wärmeübergang und Abgasverluste dazukommen. Ein „Wirkungsgrad über
Carnot“ ist kein Fortschritt, sondern ein Rechenfehler.

**Aber:** Carnot gilt für Wärmekraftmaschinen, nicht für Wärmepumpen. Eine
Wärmepumpe ist eine Kältemaschine rückwärts; ihre **Leistungszahl** COP ist
$Q_{\text{heiss}} / W$ und kann größer als 1 sein, weil sie Umweltwärme
„hochpumpt“. Deshalb ist „Wirkungsgrad 350 %“ bei einer Wärmepumpe kein Verstoß
gegen die Physik – aber auch kein Freifahrtschein: Der COP sinkt mit steigender
Vorlauftemperatur.

> **Vorlesungsbeispiel Rumpfgeschwindigkeit vs. Foiling:** Ein Verdrängerboot ist
> physikalisch bei ~4,5·√(LWL) km/h begrenzt – die Welle wächst mit der
> Geschwindigkeit. Ein Foiler hebt den Rumpf aus dem Wasser und verlässt das
> Regime. Genauso ist „mehr kW“ nicht immer die Lösung: Ein anderes
> Systemregime (Wärmepumpe statt Kessel, Öffi statt Auto, Gleichstrom statt
> Wechselstrom) kann eine scheinbar harte Grenze verschieben. Aber nur, wenn man
> das Regime wirklich wechselt – nicht, indem man am alten Regime optimiert.

---

### Exergie in der Raumwärme: die primitive Nutzung

Der Exergieanteil von Wärme bei Temperatur $T$ gegenüber Umgebung $T_0$ ist
$Ex = Q(1 - T_0/T)$. Bei 20 °C Umgebung:

| Wärme bei | Exergieanteil |
|---:|---:|
| 21 °C (Raum) | **0,3 %** |
| 35 °C (Fußbodenheizung) | **4,9 %** |
| 55 °C (Heizkörper) | **10,7 %** |
| 90 °C (Fernwärme) | **19,3 %** |
| 1.900 °C (Gasflamme) | **86,5 %** |

Eine Gasheizung vernichtet damit **>90 % der Exergie**: Sie nutzt 86,5 %
hochwertige chemische Energie, um 4,9 % Niedertemperaturwärme zu liefern.
Eine Wärmepumpe mit COP 3,5 liefert dieselbe Wärme mit ~17 %
Exergieeffizienz, eine direkte Elektroheizung mit ~5 %. Deshalb ist
„Raumwärme“ die **primitivste** Energienutzung – und der größte Hebel.
Details: `../01_Gruppe-1-National/09_Raumwaerme-und-Kuehlung.md`.

---

## 2. Einheiten – die häufigsten Fehler

| Größe | Einheit | Bedeutung | Beispiel |
|---|---|---|---|
| Energie | J, Wh, kWh, MWh, TWh, PJ | Menge | 1 kWh = 3,6 MJ |
| Leistung | W, kW, MW, GW | Menge pro Zeit | 1 kW × 1 h = 1 kWh |
| Arbeit | J = W·s | Kraft × Weg | 1 kWh = 3,6 Mio. J |
| Wärmemenge | J, kWh, PJ | Energie | 1 m³ Wasser um 1 K = 1,16 kWh |

**Merksätze:**

- **kW ≠ kWh.** kW ist die Geschwindigkeit, kWh ist die Menge. „Ein 3-kW-Windrad
  erzeugt 3 kWh“ ist falsch; es erzeugt in einer Stunde bei Nennleistung 3 kWh,
  im Jahr bei 2.000 Volllaststunden 6.000 kWh.
- **kWp ≠ kW.** kWp ist die Gleichstrom-Nennleistung eines PV-Moduls unter
  Standard-Testbedingungen (1.000 W/m², 25 °C). Der Wechselrichter begrenzt auf
  kW AC; die Einspeisung ist kleiner als kWp × Stunden.
- **Volllaststunden** = Jahresenergie / Nennleistung. Sie sind die ehrliche
  Vergleichszahl: PV in Österreich 900–1.100 h, Wind 2.000–2.500 h, Laufwasser
  4.000–5.000 h, Speicherwasser 2.500–3.500 h, KKW 7.000–8.000 h.
- **Primärenergie ≠ Endenergie ≠ Nutzenergie.** Primär = Ressource (inkl.
  Umwandlungsverluste), End = beim Verbraucher ankommend, Nutzen = am Ende
  wirklich geleistete Arbeit/Wärme. Eine Wärmepumpe senkt die Endenergie, nicht
  die Nutzenergie.
- **1 TWh = 3,6 PJ.** 292,8 TWh = 1.054,1 PJ. 1 MWh = 3,6 GJ.
- **1 MW ein Jahr = 8,76 GWh.** 1 GW ein Jahr = 8,76 TWh. Das ist der schnellste
  Überschlag für „Leistung × Zeit“.

### Die drei Zahlen, die man im Kopf haben sollte

| | Wert | Rechnung |
|---|---:|---|
| Österreichs Endenergie | 292,8 TWh | 1.054,1 PJ / 3,6 |
| Österreichs Stromverbrauch | 63,9 TWh | 21,8 % der Endenergie |
| Ein Haushalt (1 Person, 2.000 kWh/a) | 2 MWh | 0,002 TWh |

Ein großes Rechenzentrum mit 1 GW Dauerleistung verbraucht **8,76 TWh/a** – mehr
als ein Achtel des österreichischen Stromverbrauchs. Das ist die Größenordnung,
die man bei „5 GW Rechenzentrum“ verstehen muss: Es sind nicht 5 GWh, es sind
**43,8 TWh/a**, wenn es dauerhaft läuft.

---

## 3. Wirkungsgrade und die Kette der Verluste

Der Gesamtwirkungsgrad ist das Produkt der Teilwirkungsgrade:

$$\eta_{\text{ges}} = \eta_1 \cdot \eta_2 \cdots \eta_n$$

Beispiel Verbrenner-Pkw: Tank → Motor 35 %, Getriebe 95 %, Reifen/Rollen 90 %,
Leerlauf/Teillast 80 % → **24 %** an der Kurbel, an den Rädern weniger. Ein
E-Auto: Batterie → Wechselrichter 97 %, Motor 95 %, Getriebe 97 % → **89 %**.
Deshalb braucht dasselbe Fahrzeug mit Strom rund ein Drittel der Endenergie –
aber nicht null Energie, und nicht null Fläche, Reifen, Stau oder Infrastruktur.

### Energiegehalt und Energiedichte

| Stoff | Energiedichte (bezogen auf) | Bemerkung |
|---|---:|---|
| Holz (lufttrocken) | 4,0 kWh/kg | 15–20 % Wasser; Heizwert < Brennwert |
| Pellets | 4,8 kWh/kg | genormt, rieselfähig |
| Erdgas | 13,9 kWh/kg | ~10 kWh/m³ bei Normbedingungen |
| Benzin/Diesel | 12,0–12,7 kWh/kg | ~8,6–9,8 kWh/l |
| Wasserstoff (LHV) | 33,3 kWh/kg | 0,09 kg/m³ → 3 kWh/m³; Speicherproblem |
| Lithium-Ionen-Batterie | 0,15–0,25 kWh/kg | 60-kWh-Akku ≈ 300–400 kg |
| Pumpspeicher (100 m) | 0,27 kWh/m³ | 1 m³ Wasser, 100 m Fallhöhe, 100 % ideal |
| Druckluft 200 bar | ~0,03 kWh/kg | gering, deshalb selten |

**Konsequenz:** Wasserstoff ist massenbezogen hervorragend, volumenbezogen
katastrophal. Deshalb braucht er entweder 350–700 bar, −253 °C oder chemische
Träger. „Einfach 3–7 % H₂ ins Gasnetz“ klingt gut, scheitert aber an der
**Mischbarkeit**: Gas breitet sich mit Schallgeschwindigkeit im Rohr aus, nicht
mit Lichtgeschwindigkeit wie Elektrizität. Man muss H₂ an der Mischstelle
bereitstellen, nicht „irgendwo einspeisen“. Und Wasserstoff macht Stahl spröde,
Dichtungen undicht und die Brennwertbilanz anders. Die Infrastruktur ist nicht
„schon da“ – sie ist für Methan gebaut.

---

## 4. Die „goldene Formel“ der Windkraft

$$P = \frac{1}{2}\,\rho\,A\,v^3\,c_p$$

- $\rho$ Luftdichte (~1,225 kg/m³ bei 15 °C, sinkt mit Höhe und Wärme),
- $A$ Rotorfläche = $\pi r^2$,
- $v$ Windgeschwindigkeit in m/s,
- $c_p$ Leistungsbeiwert.

**Betz-Grenze:** $c_p^{\max} = 16/27 = 0{,}593$. Kein Windrad kann dem Wind mehr
als 59,3 % der kinetischen Energie entziehen, weil der Wind sonst hinter dem
Rotor stehen bliebe. Moderne Anlagen erreichen 0,45–0,50.

**Die Kubik ist der Punkt:** Doppelte Windgeschwindigkeit = achtfache Leistung.
Deshalb sind Standort, Nabenhöhe und Repowering so viel wichtiger als „mehr
Anlagen“. Ein 7-MW-Rad mit 170 m Nabenhöhe ersetzt acht alte 1,8-MW-Räder – bei
gleicher Fläche und mehr Ertrag.

---

## 5. Speicher – die ehrliche Rechnung

Ein Speicher hat **zwei** Kenngrößen, die man nicht verwechseln darf:

- **Energie** (kWh, MWh, GWh): wie viel kann er abgeben?
- **Leistung** (kW, MW, GW): wie schnell?

Beispiel Pumpspeicher: 1 Mio. m³ Wasser, 100 m Fallhöhe:
$E = \rho g V h = 1000 \cdot 9{,}81 \cdot 10^6 \cdot 100 / 3{,}6\cdot10^6 = 272$ MWh
(ideal). Mit Wirkungsgrad 0,8 sind es 218 MWh. Um 1 GW für 8 Stunden zu liefern,
braucht man 8 GWh – also 40-mal diese Anlage. Deshalb sind Pumpspeicher
**Leistungsspeicher**, keine Wochenspeicher.

**Österreich:** Speicherkraftwerke 8.238 MW, Laufkraft 4.496 MW. Die
Jahreserzeugung der Speicherkraftwerke ist ~12 TWh, die nutzbare
Speicherenergie aber nur wenige TWh. Das Modell rechnet konservativ mit 3 TWh
nutzbarem Jahresspeicher.

---

## 6. Negawatt

**Negawatt** (Amory Lovins, 1989, durch einen Tippfehler aus „Megawatt“) ist die
Einheit der **eingesparten** Leistung. Eine Negawattstunde ist die sauberste
Kilowattstunde: Sie muss nicht erzeugt, nicht transportiert, nicht gespeichert
und nicht importiert werden.

Die Reihenfolge der Energiepolitik ist deshalb:

1. **Vermeiden** (Nutzenergie mit weniger Endenergie bereitstellen),
2. **Effizienz** (bessere Umwandlung),
3. **Substitution** (fossil → erneuerbar),
4. **Erzeugung** (zubauen),
5. **Speicher/Importe** (Rest).

Wer mit 4 beginnt, baut teurer und langsamer. Wer 1 und 2 überspringt, zahlt
die Differenz in Netzen, Speichern und Importen.

---

## 7. Zehn Rechnungen, die man können muss

1. 1 MW dauerhaft = **8,76 GWh/a**.
2. 1 TWh = **3,6 PJ**; 292,8 TWh = **1.054 PJ**.
3. 3-kW-PV, 1.000 Volllaststunden = **3.000 kWh/a**.
4. 7-MW-Windrad, 2.300 h = **16,1 GWh/a**.
5. 1 l Diesel = **9,8 kWh**; 6 l/100 km = **0,59 kWh/km**.
6. 1 E-Auto, 18 kWh/100 km = **0,18 kWh/km**; Faktor 3,3 weniger als Diesel.
7. Wärmepumpe COP 3,5, 20.000 kWh Wärme = **5.714 kWh Strom**.
8. Gasheizung 90 %, 20.000 kWh Wärme = **22.222 kWh Gas**.
9. 1 m³ Wasser, 100 m = **0,27 kWh** ideal.
10. 1 kg H₂ = **33,3 kWh**; Elektrolyse mit 65 % = **51 kWh Strom/kg**.

---

## 7b. Graue Energie

**Graue Energie** ist die Energie, die in Herstellung, Transport, Montage und
Entsorgung eines Gutes steckt – also Emissionen, die nicht am Schornstein
entstehen. Größenordnungen:

| Gut | Graue Emissionen |
|---|---:|
| Pkw (Verbrenner) | 5–7 t CO₂e |
| Pkw (Elektro, 60 kWh) | 8–12 t CO₂e |
| Gebäude-Neubau | 300–500 kg CO₂e/m² |
| Sanierung | 50–150 kg CO₂e/m² |

**Merksatz:** Das Auto, das ich nicht baue, kann nicht emittieren. Das
Gebäude, das ich nicht baue, braucht keinen Beton. Suffizienz ist die
billigste Dekarbonisierung – aber sie taucht in keiner Betriebsbilanz auf.

---

## 8. Begriffe, die gerne verwechselt werden

| Begriff | Bedeutung | Nicht verwechseln mit |
|---|---|---|
| Engpassleistung | maximale Dauerleistung eines Kraftwerks | Jahreserzeugung |
| Regelarbeitsvermögen (RAV) | langjährige mittlere Jahreserzeugung | installierte Leistung |
| Eigendeckung | Anteil des Verbrauchs, den die eigene Anlage deckt | Eigenverbrauch |
| Eigenverbrauch | Anteil der Erzeugung, der vor Ort verbraucht wird | Autarkie |
| Autarkie | Unabhängigkeit von externen Netzen | Selbstversorgung im Jahresmittel |
| Grundlast | Band, das dauerhaft läuft | „immer verfügbar“ |
| Spitzenlast | kurzzeitige Nachfragespitze | Regelenergie |
| Regelenergie | systemische Vorhaltung für Frequenzhaltung | bilanzieller Ausgleich |
| Blackout | großflächiger, ungeplanter Ausfall | geplante Abschaltung |
| Brownout | Spannungsabsenkung zur Lastreduktion | Blackout |

**Saldierender Zähler:** Ein Drehstromzähler saldiert die drei Phasen. Wer auf
L1 100 W einspeist und auf L2 100 W bezieht, zahlt netto null – physikalisch
fließt der Strom aber über den Neutralleiter und belastet das Netz. Deshalb ist
die „Einspeisung über die Steckdose“ (800 W) nur mit fest verdrahteter,
netzbetreiberkonformer Anlage zulässig; mehrere Haushalte auf derselben Phase
sind ein Unsymmetrieproblem.

---

## 9. Merksätze für die Prüfung

- Energie wird umgewandelt, nicht erzeugt.
- Exergie ist die Qualität, Anergie die Restwärme.
- Carnot begrenzt Wärmekraftmaschinen, nicht Wärmepumpen.
- Betz begrenzt Windräder auf 59,3 %.
- kW ist Leistung, kWh ist Energie.
- 1 MW ein Jahr = 8,76 GWh.
- Die sauberste kWh ist die, die man nicht braucht.
- Der Winter entscheidet über das System, nicht der Jahresdurchschnitt.
