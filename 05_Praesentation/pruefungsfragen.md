# Prüfungsfragen — 30 Fragen mit Kurzantworten

Die Fragen sind so formuliert, dass sie als **Fragenkatalog** für die
Stundenwiederholung taugen. Jede Antwort hat eine Zahl oder eine Definition –
keine Romane.

---

## A. Energiebegriff

**1. Was ist Energie – und warum ist „Energieverbrauch“ physikalisch falsch?**
Energie ist die Fähigkeit eines Systems, Arbeit zu verrichten. Sie wird nicht
erzeugt oder verbraucht, sondern umgewandelt (Energieerhaltung). „Verbrauch“
meint die Umwandlung von Exergie in Anergie.

**2. Was ist der Unterschied zwischen Exergie und Anergie?**
Exergie ist der nutzbare, gerichtete Teil der Energie (Strom, Arbeit,
chemische Bindungsenergie). Anergie ist der nicht mehr nutzbare Teil
(Umgebungswärme). Jede Umwandlung erzeugt Entropie und vernichtet Exergie.

**3. Was besagt der zweite Hauptsatz – und was folgt für Kraftwerke?**
Wärme fließt freiwillig nur von warm nach kalt; der Carnot-Wirkungsgrad
$\eta_C = 1 - T_k/T_w$ ist die Obergrenze. Ein Kraftwerk mit 600 °C Dampf und
30 °C Kühlung hat $\eta_C \approx 65\,\%$, real 40–46 %.

**4. Warum ist ein COP von 3,5 bei einer Wärmepumpe kein Perpetuum mobile?**
Die Wärmepumpe „pumpt“ Umweltwärme auf ein höheres Temperaturniveau; sie
erzeugt keine Energie, sondern verschiebt sie. Der COP ist Wärmeabgabe pro
eingesetzter Arbeit, keine Energiebilanz.

**5. Was besagt die Betz-Grenze?**
Ein Windrad kann dem Wind maximal $16/27 = 59{,}3\,\%$ der kinetischen
Energie entziehen. Moderne Anlagen erreichen 45–50 %.

**6. Warum ist die Windleistung von der dritten Potenz der Geschwindigkeit
abhängig?**
$P = \tfrac12 \rho A v^3 c_p$. Doppelte Windgeschwindigkeit = achtfache
Leistung. Deshalb sind Standort und Nabenhöhe entscheidend.

**7. Was ist der Unterschied zwischen kW und kWh?**
kW ist Leistung (Menge pro Zeit), kWh ist Energie (Menge). 1 kW × 1 h = 1 kWh.
Ein 3-kW-Windrad erzeugt nicht „3 kWh“, sondern bei 2.000 Volllaststunden
6.000 kWh/a.

**8. Wie viel Energie liefert 1 MW dauerhaft in einem Jahr?**
$1\,\text{MW} \times 8.760\,\text{h} = 8{,}76\,\text{GWh}$.

**9. Wie viel Energie steckt in 1 kg Wasserstoff – und was braucht die
Elektrolyse?**
33,3 kWh/kg (LHV). Die Elektrolyse braucht bei 65 % Wirkungsgrad ca.
51 kWh Strom pro kg.

**10. Wie viel Energie speichert 1 m³ Wasser bei 100 m Fallhöhe?**
$E = \rho g V h = 1000 \cdot 9{,}81 \cdot 1 \cdot 100 = 981\,\text{kJ}
= 0{,}27\,\text{kWh}$ (ideal).

**11. Nenne die Energiedichte von Holz, Öl, Wasserstoff und Batterie.**
Holz 4 kWh/kg, Öl 12 kWh/kg, H₂ 33,3 kWh/kg, Li-Ionen-Batterie
0,15–0,25 kWh/kg. Wasserstoff ist massenbezogen top, volumenbezogen schwach.

**12. Warum sinkt die Endenergie, obwohl die Nutzenergie gleich bleibt?**
Weil die Umwandlung effizienter wird: Gasheizung 0,9 → Wärmepumpe 3,5;
Verbrenner 0,25 → E-Auto 0,75. Weniger Endenergie für dieselbe Wärme/Fahrt.

**13. Was ist eine Negawattstunde?**
Eine eingesparte Kilowattstunde. Sie muss nicht erzeugt, transportiert,
gespeichert oder importiert werden – die billigste und sauberste kWh.

**14. Warum ist Wasserstoff in der Heizung ineffizient?**
Die Kette Strom → H₂ → Wärme hat 45–55 %; die direkte Wärmepumpe 300–400 %.
H₂ ist ein Molekül für Moleküle (Stahl, Chemie), nicht für Wärme.

---

## B. Stromnetz

**15. Warum steigt die Frequenz, wenn die Erzeugung steigt?**
Weil die Generatoren entlastet werden und sich schneller drehen. 1 MW
Überschuss verschiebt die Frequenz um ca. 0,067 mHz; die Netzkennlinie liegt
bei 15.000–20.000 MW/Hz.

**16. Nenne die drei Regelreserven mit Zeit und Größe.**
PRR/FCR: <30 s, 30 min, ±65 MW in AT. SRR/aFRR: 5 min Rampe, 4 h, ±225 MW.
TRR/mFRR: 5 min, 4 h, +235/−195 MW.

**17. Was ist die Merit Order?**
Die Einsatzreihenfolge der Kraftwerke nach Grenzkosten. Die teuerste noch
benötigte Einheit setzt den Preis (Marginal Pricing).

**18. Was besagt das (n−1)-Prinzip?**
Bei Ausfall eines beliebigen Betriebsmittels darf keine Grenzwertverletzung
bestehen bleiben. Deshalb werden Leitungen nicht bis 100 % belastet.

**19. Was war die Ursache des Iberien-Blackouts 2025?**
Kein Erzeugungsmangel, kein Cyberangriff: unkontrollierter Spannungsanstieg,
Verlust der Spannungskontrolle, Oszillationen und kaskadierende Abschaltungen
inverterbasierter Erzeuger. Lehre: Spannung ≠ Frequenz; grid-forming und
Schutzsettings sind entscheidend.

**20. Was ist der Unterschied zwischen grid-following und grid-forming?**
Grid-following folgt der Netzspannung und speist Wirkleistung ein;
grid-forming bildet Spannung und Frequenz aktiv und liefert Trägheit und
Blindleistung. Ein Netz mit hohem Inverteranteil braucht grid-forming.

**21. Warum saldiert ein Drehstromzähler – und warum ist das kein Freibrief?**
Er saldiert die drei Phasen (L1, L2, L3). Kaufmännisch ist 100 W rein und
100 W raus null; physikalisch fließt Strom über den Neutralleiter und belastet
das Netz. Schieflast bleibt ein Problem.

**22. Was ist Unbundling?**
Die Trennung von Erzeugung, Netz und Vertrieb. Österreich hat rund 120
Netzbetreiber; die Welser sind der größte nicht vollständig entbundelte Player.

**23. Was ist der Unterschied zwischen Eigenverbrauch und Eigendeckung?**
Eigenverbrauch = selbst verbrauchter PV-Strom / PV-Erzeugung.
Eigendeckung = selbst verbrauchter PV-Strom / Haushaltsverbrauch.

**24. Warum ist Strom nur 22 % der Endenergie – und warum ist das wichtig?**
Weil Wärme und Verkehr überwiegend fossil sind. Wer nur Strom dekarbonisiert,
adressiert 22 % des Systems. Die Energiewende ist zu 78 % eine Wärme- und
Verkehrswende.

---

## C. Erneuerbare und Speicher

**25. Nenne typische Volllaststunden.**
PV 900–1.100 h, Wind 2.000–2.500 h, Laufwasser 4.000–5.000 h,
Speicherwasser 2.500–3.500 h.

**26. Warum hat PV im Winter wenig Ertrag?**
Kurze Tage, niedriger Sonnenstand, häufige Bewölkung. Deshalb ist der Winter
das Speicher- und Importproblem, nicht der Sommer.

**27. Warum ist die Speicherleistung nicht die Speicherenergie?**
Ein Pumpspeicher kann 1 GW leisten, aber nur wenige Stunden. Die Energie
(GWh) und die Leistung (GW) sind zwei verschiedene Kenngrößen.

**28. Was ist die Biomasse-Kaskade?**
Material → Wärme → Strom → Asche. Biomasse zuerst stofflich und als Wärme
nutzen, Strom nur als Koppelprodukt. Nicht „Biomasse verstromen, weil sie
CO₂-neutral ist“.

**29. Warum ist die Jahresbilanz kein Beweis für Versorgungssicherheit?**
Weil Erzeugung und Nachfrage saisonal auseinanderfallen. 2050: Jahresbilanz
10 TWh Import, aber 23 TWh Winterlücke und 13 TWh Sommerüberschuss.

**30. Was ist No-regret?**
Eine Maßnahme, die unter allen Narrativen und in beiden Pfaden sinnvoll ist:
Effizienz, Sanierung, Wärmepumpen, Netze, PV, Wind, Bahn/Rad, Tempolimit,
Pendlerreform. Nicht No-regret: H₂-Heizung, neue Straßen, CCS für alles.

---

## D. Recht und Szenario

**31. Was ist der Unterschied zwischen ElWOG und ElWG?**
ElWOG ist das geltende Elektrizitätswirtschafts- und -organisationsgesetz;
ElWG ist der geplante Nachfolger (Digitalisierung, neue Marktrollen). Er ist
in dieser Legislaturperiode nicht beschlossen worden.

**32. Was regelt die TAEV 2020?**
Die Tarifstruktur und Netzentgelte – wer zahlt wie viel für Netznutzung. Sie
ist der Hebel für Leistungs- und Flexibilitätstarife.

**33. Was ist der Klimarat – und warum ist er relevant?**
Ein vom Nationalrat eingesetzter Bürger:innenrat (2022): 84 zufällig
Ausgewählte, sechs Wochenenden, 93 Empfehlungen. Er ist die legitimste
verfügbare Bürgermeinung – u. a. 90/50/30, Verbrenner-Ende 2027,
Pendlerreform, Parkraum.

**34. Warum 23 TWh Winterimport – und warum ist das kein Widerspruch zum
nationalen Ansatz?**
Weil der Winter 23 TWh Lücke hat, obwohl die Jahresbilanz fast ausgeglichen
ist. Der nationale Ansatz maximiert die heimische Erzeugung, sichert aber die
Restlücke vertraglich und kapazitiv ab. 87 % Selbstversorgung, nicht 100 %.

**35. Warum 13 % vs. 23 % Importquote?**
G1 baut mehr heimische Erzeugung (121 vs. 113 TWh) und importiert weniger
H₂/E-Fuels; G2 setzt auf europäische Arbeitsteilung. Der Unterschied kostet
G1 ca. 24 Mrd. € mehr Investition, spart aber Importrisiko.

**36. Was ist die zentrale politische Botschaft des Plans?**
Nicht „mehr Strom“, sondern „weniger fossile Struktur“: Wärme, Verkehr,
Industrie. Und: Der Winter entscheidet, nicht das Jahr.
