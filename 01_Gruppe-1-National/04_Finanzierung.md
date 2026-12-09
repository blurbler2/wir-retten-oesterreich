# 04 Finanzierung — 146 Mrd. €, wer zahlt, was zurückkommt

## 1. Die Summe

| Posten | Investition bis 2050 | Jahreskosten (annualisiert) |
|---|---:|---:|
| Gebäudesanierung | 55,0 Mrd. € | 3,90 Mrd. €/a |
| Photovoltaik (+29,9 TWh) | 19,9 | 1,60 |
| Netzausbau | 16,0 | 1,14 |
| Wärmepumpen (Mehrkosten) | 14,0 | 0,99 |
| Batterien (40 GWh) | 12,8 | 1,36 |
| Wind (+19,5 TWh) | 12,7 | 1,16 |
| Sonstiges (Speicher, H₂, Digitalisierung) | 8,0 | 0,57 |
| Elektrolyse (3,9 GW) | 3,6 | 0,36 |
| Wasserkraft (+4,5 TWh) | 4,0 | 0,26 |
| Biomasse | 0,2 | 0,02 |
| **Investitionen** | **146,2** | **11,35** |
| Importe (Betrieb) | – | **2,59** |
| **Gesamt** | **146,2** | **13,94 ≈ 13,9 Mrd. €/a** |

**Nutzungsdauern der Annuität (WACC 5 %):** Sanierung 25 a, PV 30 a,
Netz 25 a, Wärmepumpen 25 a, Batterien 15 a, Wind 25 a, Sonstiges 25 a,
Elektrolyse 20 a, Wasser 50 a, Biomasse 25 a. Die 11,35 Mrd. €/a sind die
Summe der postenspezifischen Annuitäten – nicht 146,2 × 20-Jahres-Faktor
(der wäre 11,7). Die Spaltensumme der gerundeten Zeilen ist 11,36; ungerundet
11,35.

**Strategische Reserve (separat, in „Sonstiges“ enthalten):** 6 GW
H₂-ready Gasturbinen aus dem bestehenden thermischen Bestand (6,79 GW),
Umrüstung ~0,5 Mrd. €, Brennstoff 3 TWh H₂/Biomethan. Sie schließt die
Restlücke bei 12 GW Kuppelkapazität auf **0 TWh Lastabwurf** (Modell S).
Damit bleibt der Kern bei 146,2 Mrd. €; die Versicherung ist keine neue
Großtechnologie.

**Nicht enthalten (aber nötig):**

| Posten | Größe | Warum |
|---|---:|---|
| Steuerbarkeit/Cybersecurity | 2–3 Mrd. € einmalig | ohne sie kein flexibles System |
| Suffizienz/graue Energie | ~2 Mrd. € | Reparatur, Recycling, Materialpässe |
| **Klimaanpassung** | **2,3 Mrd. €/a** | Hitze, Wasser, Wald, Gesundheit |
| Klimaschäden (Status quo) | **2 → 10 Mrd. €/a** | steigen ohne Anpassung |

Die 146 Mrd. € sind **Mitigation**. Anpassung ist die Versicherung – sie
kommt zusätzlich, ist aber billiger als die Schäden (2 → 10 Mrd. €/a).

**Einordnung:**

- 146,2 Mrd. € über 25 Jahre = **5,85 Mrd. €/a** undurchsichtig, **11,35 Mrd. €/a**
  annualisiert (WACC 5 %, nutzungsdauergewichtete Annuität).
- Das sind **643 €/Person/a** bzw. **~2.500 €/Haushalt/a** – aber nicht als
  Zusatzrechnung, sondern als **Ersatz** für heutige Importe, Heizkosten und
  Autokosten.
- Die heutige Energieimportrechnung beträgt **12,7 Mrd. €/a**. Die
  Jahreskosten 2050 liegen bei **13,9 Mrd. €/a** – also in derselben
  Größenordnung, aber mit heimischer Wertschöpfung statt Importabhängigkeit.
- Dazu kommen **2,3 Mrd. €/a Anpassung** und **2–3 Mrd. € Steuerbarkeit**.
  Selbst mit diesen Posten bleibt die Summe unter den **~24 Mrd. €/a**, die
  Importe + Klimaschäden + externe Verkehrskosten heute verursachen.

![Jahreskosten 2050](../03_Modell/abbildungen/kosten.png)

**Statische Amortisation:** 146,2 Mrd. € / (12,7 − 2,59) Mrd. €/a ≈ **14,5 Jahre**.
Das ist eine grobe Kennzahl (ohne Diskontierung, ohne O&M, ohne Preisentwicklung),
aber sie zeigt: Es ist keine „zusätzliche“ Belastung, sondern eine **Umschichtung
von Betriebs- zu Kapitalkosten**.

---

## 2. Wer zahlt

```mermaid
flowchart LR
  A[Private Haushalte] -->|Sanierung, WP, Auto, PV| B[146 Mrd. €]
  C[Unternehmen] -->|Industrie, Gewerbe, Flotten| B
  D[Netzentgelte] -->|16 Mrd. € Netz| B
  E[Öffentliche Budgets] -->|Förderung, Bahn, Rad| B
  F[Kapitalmarkt] -->|Green Bonds, EIB, Banken| B
  G[CO₂-Preis, Maut, Steuern] -->|Lenkung + Einnahmen| B
  B --> H[Sanierung, PV, Wind, Netze, Speicher]
  H --> I[Weniger Importe, weniger externe Kosten]
  I --> J[Wertschöpfung, Arbeitsplätze, Resilienz]
```

### Größenordnungen der Finanzierung

| Quelle | Anteil | Instrument |
|---|---:|---|
| Private Haushalte/Unternehmen | 45–55 % | Eigenkapital, Kredite, Contracting |
| Regulierte Netzentgelte | 10–12 % | Netzausbau, Anschlüsse |
| Öffentliche Budgets (Bund/Länder/EU) | 20–25 % | Förderung, Bahn, Rad, Forschung |
| Kapitalmarkt | 15–20 % | Green Bonds, EIB, Banken |

Das ist keine exakte Buchhaltung, sondern eine **Finanzierungslandkarte**. Die
entscheidende politische Frage ist nicht „Woher kommt das Geld?“, sondern
**„Wer trägt das Risiko, wenn es teurer wird?“**

---

## 3. Die Verteilungswirkung

### Haushalte

| Haushaltstyp | Heute | 2050 | Anmerkung |
|---|---:|---:|---|
| Stadtwohnung, kein Auto | 1.500 €/a Energie | 1.200 €/a + Netz | profitiert |
| Landhaus, 2 Autos, Gasheizung | 6.000–9.000 €/a | 3.500–5.000 €/a | profitiert langfristig, braucht Vorfinanzierung |
| Energiearmut | >10 % Einkommen | Gefahr der Überforderung | braucht Förderung/Zuschuss |

**Das Problem:** Die Transformation ist **kapitalintensiv** und trifft
Haushalte, die nicht investieren können. Deshalb:

- **Klimabonus** pro Kopf (nicht pro Verbrauch) zurückzahlen.
- **Förderung** einkommensabhängig, nicht Gießkanne.
- **Mietrecht:** Split-Incentive lösen (Vermieter investiert, Mieter spart).
- **Contracting:** Investition ohne Eigenkapital, Rückzahlung aus Ersparnis.
- **Sozialtarif** für Strom/Gas, gezielt, nicht pauschal.

### Auto-Haushalte

Ein Auto kostet **4.000–8.000 €/a** (Abschreibung, Versicherung, Treibstoff,
Service, Parken). 5,29 Mio. Pkw × 6.000 € = **~32 Mrd. €/a private
Mobilitätsausgaben**. Wer auf 3 Mio. Pkw reduziert, spart **12–18 Mrd. €/a** –
aber nur, wenn es Öffi/Rad/Carsharing gibt. Die Verkehrswende ist deshalb
**keine Verzichts-, sondern eine Ausgabenverschiebung**: weniger Blech, mehr
Takt.

### Industrie

- **ETS/CBAM** internalisieren CO₂.
- **Transformationsfonds** für H₂-Stahl, Zement, Chemie.
- **IPCEI** und EU-Beihilfe für Erstinvestitionen.
- **Langfristige Abnahmeverträge** (Contracts for Difference) für H₂.

### Regionen

- Wind-/PV-Gemeinden: **1–2 ct/kWh** Beteiligung, Bürgerenergie.
- Sanierung: **lokale Wertschöpfung** (Handwerk, Planung, Material).
- Netze: **regulierte Rendite**, aber planbar.

---

## 4. Was zurückkommt

| Effekt | Größe | Quelle/Logik |
|---|---:|---|
| Vermiedene Energieimporte | **~10 Mrd. €/a** | 12,7 − 2,6 |
| Vermiedene externe Verkehrskosten | **~5–10 Mrd. €/a** | Teil der 19 Mrd. € |
| Wertschöpfung im Land | **~8–12 Mrd. €/a** | Bau, Betrieb, Wartung |
| Arbeitsplätze | **50.000–70.000** | 5,8 Mrd. €/a / 100.000 €/Job |
| CO₂-Vermeidung | **~58 Mt/a** | 68 → 9,6 Mt |
| Vermiedene Klimaschäden | nicht monetarisiert | Risiko |

**Wichtig:** Die 50.000–70.000 Arbeitsplätze sind **Brutto** und
**Größenordnung**. Ihnen stehen Arbeitsplätze in fossilen Importketten
gegenüber, die ohnehin im Ausland liegen. In Österreich sind es vor allem
Bau, Elektro, Handwerk, Planung, IT – Berufe, die nicht ausgelagert werden
können.

---

## 5. Was es nicht ist

- **Keine neue Schulden in Höhe von 146 Mrd. €.** Ein großer Teil ist
  privat finanziert und ohnehin fällige Ersatzinvestition (Heizungen, Autos,
  Dächer).
- **Keine Subvention für Reiche.** PV und E-Auto sind heute noch
  einkommensstark; die Förderung muss degressiv und einkommensabhängig sein.
- **Keine Einmalzahlung.** Es ist ein Investitionspfad über 25 Jahre, mit
  steigenden Ausgaben in den 2030ern und sinkenden nach 2040.
- **Kein Nullsummenspiel.** Die Alternative (weiter importieren) kostet
  ebenfalls, nur ohne heimische Wertschöpfung und mit Preisrisiko.
- **Keine Anpassung.** Die 146 Mrd. € sind Mitigation; Hitze, Hochwasser,
  Waldbrand und Gesundheit kosten zusätzlich – und wachsen ohne Anpassung.

---

## 6. Der Vergleich mit dem Nichtstun

| Szenario | Kosten 2025–2050 | Risiko |
|---|---:|---|
| **Weiter wie heute** | 25 × 12,7 = **317 Mrd. €** Importe + **50–250 Mrd. €** Klimaschäden | Ölpreis, Gaspreis, Geopolitik, CO₂-Preis, Extremwetter |
| **G1** | **146 Mrd. €** Investition + 25 × 2,6 = 65 Mrd. € Importe + **58 Mrd. €** Anpassung = **269 Mrd. €** | Baukosten, Genehmigungen, Akzeptanz |
| **Differenz** | **~50–300 Mrd. €** weniger (je nach Klimaschaden) | – |

Diese Rechnung ist bewusst einfach: Sie lässt Diskontierung, Inflation,
Preisänderungen und O&M weg. Aber die Größenordnung ist eindeutig: **Das
Nichtstun ist nicht billiger, es ist nur später und unsicherer.**

---

## 7. Finanzpolitische Empfehlungen

1. **CO₂-Preis** auf 120–240 €/t bis 2030 (Klimarat: 240 €/t), mit
   Klimabonus.
2. **Kreditprogramme** der EIB/AWS für Sanierung und PV, zinsgünstig.
3. **Contracting** als Standard für Kommunen und Gewerbe.
4. **Netzentgelte** reformieren: Leistungsanteil, Flexibilitätsrabatt,
   keine Strafen für Wärmepumpen.
5. **Förderung** degressiv, einkommensabhängig, technologieoffen (aber nicht
   „Gießkanne“).
6. **Umschichtung** der 1,04 Mrd. € klimaschädlicher Subventionen in Öffi/Rad.
7. **Budgetäre Vorsorge** für Kostensteigerungen (10–20 % Reserve).

---

## 8. Der Satz für die Verteidigung

> „144 Milliarden über 25 Jahre klingen viel, bis man sie mit 317 Milliarden
> Importen im gleichen Zeitraum vergleicht. Die Frage ist nicht, ob wir uns
> die Energiewende leisten können, sondern ob wir uns das Weiter-so leisten
> wollen. Und: Ein großer Teil des Geldes bleibt als Lohn, Wertschöpfung und
> Steuer im Land – bei Importen bleibt nichts.“
