#!/usr/bin/env python3
"""
Varianten zu den Blindspots
===========================

Prüft die Punkte aus der Diskussion:
  - Was, wenn nur 31 TWh PV realisierbar sind (UBA-Szenario 2040)?
  - Was, wenn nur 24 TWh Wind kommen?
  - Was, wenn 4 TWh zusätzliches Biogas-CHP im Winter verfügbar sind?
  - Was, wenn die Nachfrage um 10 % steigt?
  - Was, wenn das Wind-/PV-Jahr um 15 % schlechter ist?

Aufruf: python3 varianten.py
Erzeugt: varianten.csv, varianten.md
"""

from __future__ import annotations

import copy
from pathlib import Path

import pandas as pd

import modell as m

HERE = Path(__file__).resolve().parent


def variant(name: str, *, pv: float | None = None, wind: float | None = None,
            bio_el: float = 0.0, demand: float = 1.0,
            yield_factor: float = 1.0) -> dict[str, float]:
    s = copy.deepcopy(m.G1)
    if pv is not None:
        s.generation["PV"] = pv
    if wind is not None:
        s.generation["Wind"] = wind
    if bio_el:
        s.generation["Biomasse"] += bio_el
    if demand != 1.0:
        for sec in s.final:
            for c in s.final[sec]:
                s.final[sec][c] *= demand
        s.h2_demand *= demand
        s.h2_domestic *= demand
    if yield_factor != 1.0:
        for g in ("PV", "Wind", "Wasserkraft"):
            s.generation[g] *= yield_factor

    bal = m.annual_balance(s)
    mb = m.monthly_balance(s)
    base = m.monthly_balance(m.G1)
    base_cost = m.annual_cost(m.G1)["Jahreskosten Mrd. EUR/a"].sum()
    delta = ((mb["Restdefizit"].sum() - base["Restdefizit"].sum())
             - 0.6 * (mb["Überschuss"].sum() - base["Überschuss"].sum())
             ) * m.PRICE["Stromimport"] / 1000
    # Biogas-Brennstoffkosten (Wärme als Koppelprodukt nicht gegengerechnet)
    delta += bio_el * 100 / 1000
    return {
        "Variante": name,
        "Winterlücke (TWh)": mb["Restdefizit"].sum(),
        "Sommerüberschuss (TWh)": mb["Überschuss"].sum(),
        "Stromimport netto (TWh)": bal["Nettoimport Strom"],
        "Jahreskosten (Mrd. EUR/a)": base_cost + delta,
        "CO2 Energie (Mt)": m.emissions(s)["Verbrennung"],
    }


def main() -> None:
    rows = [
        variant("G1 Basis"),
        variant("PV nur 31 TWh (UBA 2040)", pv=31.0),
        variant("Wind nur 24 TWh", wind=24.0),
        variant("+4 TWh Biogas-CHP", bio_el=4.0),
        variant("PV 31 + Wind 24", pv=31.0, wind=24.0),
        variant("Nachfrage +10 %", demand=1.10),
        variant("Schwaches Jahr (-15 %)", yield_factor=0.85),
    ]
    df = pd.DataFrame(rows)
    df.round(2).to_csv(HERE / "varianten.csv", index=False)
    print(df.round(1).to_string(index=False))

    lines = ["# Varianten zu den Blindspots", "",
             "Erzeugt von `varianten.py`. Alle Werte TWh, Mrd. €/a, Mt.", "",
             "| Variante | Winterlücke | Sommerüberschuss | Stromimport netto | Jahreskosten |",
             "|---|---:|---:|---:|---:|"]
    for r in rows:
        lines.append(f"| {r['Variante']} | {r['Winterlücke (TWh)']:.1f} | "
                     f"{r['Sommerüberschuss (TWh)']:.1f} | "
                     f"{r['Stromimport netto (TWh)']:.1f} | "
                     f"{r['Jahreskosten (Mrd. EUR/a)']:.1f} |")
    (HERE / "varianten.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
