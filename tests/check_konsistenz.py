#!/usr/bin/env python3
"""Konsistenz-Audit für das G1/G2-Modell. Liest annahmen.yaml und die
generierten Ergebnisse. Exit 1 bei Abweichungen."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "03_Modell"))

import modell  # noqa: E402

FAILS: list[str] = []


def check(name: str, actual: float, expected: float, tol: float = 0.01) -> None:
    ok = abs(actual - expected) <= tol * max(abs(expected), 1.0)
    print(f"{'PASS' if ok else 'FAIL':4s} | {name:48s} | "
          f"ist {actual:9.2f} | soll {expected:9.2f}")
    if not ok:
        FAILS.append(name)


def main() -> int:
    ann = yaml.safe_load((ROOT / "03_Modell/annahmen.yaml").read_text(encoding="utf-8"))
    g1 = modell.G1
    cost = modell.annual_cost(g1)
    invest = float(cost["Investition Mrd. EUR"].sum())
    annual = float(cost["Jahreskosten Mrd. EUR/a"].sum())

    check("CAPEX G1 (Mrd. EUR)", invest, 146.2, 0.01)
    check("Jahreskosten G1 (Mrd. EUR/a)", annual, 13.9, 0.01)
    check("Elektrolyse-Leistung (GW_el)",
          g1.h2_domestic / modell.ELECTROLYSIS_EFF * 1e3 / 3500, 3.9, 0.03)
    check("Wasserkraft-Leistung (GW)",
          g1.generation["Wasserkraft"] * 1e3 / 3400, 14.1, 0.01)

    wg = ann["technical"]["winter_gap_months_twh"]
    month_sum = sum(wg.values())
    total = ann["technical"]["winter_gap_total_twh"]
    check("Winterlücke Monatssumme vs. 23 TWh", month_sum, total, 0.01)

    ergebnisse = json.loads((ROOT / "03_Modell/ergebnisse.json").read_text(encoding="utf-8"))
    check("G1 Nettoimport (TWh)",
          ergebnisse["kennzahlen"]["G1"]["Nettoimport Strom (TWh)"], 10.2, 0.05)

    hourly = pd.read_csv(ROOT / "03_Modell/stunden_ergebnisse.csv", index_col=0)
    a = hourly.loc["A Europa hilft (9 GW)"]
    s = hourly.loc["S 12 GW + 6 GW Reserve"]
    check("Stunde A: Import - Export (TWh)", a["Importe (TWh)"] - a["Exporte (TWh)"],
          11.2, 0.06)
    check("Stunde S: Lastabwurf (TWh)", s["Lastabwurf (TWh)"], 0.0, 0.01)
    check("Stunde S: Stunden mit Lastabwurf", s["Stunden mit Lastabwurf"], 0, 0.01)
    check("Elektrolyse A (TWh)", a["Elektrolyse (TWh)"], 13.8, 0.01)

    verboten = [
        r"gesicherte Importleistung",
        r"Import.*als Winterreserve",
        r"144\s*\+\s*65",
        r"über 4 Monate",
        r"3,4 TWh",
        r"1\.007 h",
        r"0,16 TWh",
    ]
    skip = {"12_Review-Korrekturen.md", "ROADMAP.md"}
    for f in sorted((ROOT / "01_Gruppe-1-National").glob("*.md")):
        if f.name in skip:
            continue
        text = f.read_text(encoding="utf-8")
        for pat in verboten:
            if re.search(pat, text):
                print(f"SWEEP| {f.name}: '{pat}' noch vorhanden")
                FAILS.append(f"Sweep {f.name}: {pat}")

    print("=" * 80)
    if FAILS:
        print(f"{len(FAILS)} FEHLER:")
        for x in FAILS:
            print("  ->", x)
        return 1
    print("ALLE CHECKS BESTANDEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
