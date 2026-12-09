#!/usr/bin/env python3
"""Hydro-Klimasensitivität: -10 % (4,8 TWh) und Dürre (-20 %) über 30 Jahre.

Aufruf: uv run python 03_Modell/hydro_sensitivitaet.py --jahre 1995-2024
Erzeugt: hydro_sensitivitaet.csv/.md, abbildungen/folie_hydro_sensitivitaet.png.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stundensimulation as sim  # noqa: E402
from adaequanz_analyse import load_years  # noqa: E402

HERE = Path(__file__).resolve().parent
FIG = HERE / "abbildungen"
FACTORS = (1.0, 0.9, 0.8)
SCENARIOS = {
    "A 9 GW": dict(import_cap_gw=9.0, reserve_gw=0.0, h2_twh=1.5),
    "S 12+6 GW": dict(import_cap_gw=12.0, reserve_gw=6.0, h2_twh=3.0),
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jahre", default="1995-2024")
    args = parser.parse_args()
    years = sim.parse_years(args.jahre)
    data = load_years(years)
    rows = []
    for name, kw in SCENARIOS.items():
        for factor in FACTORS:
            for year, p, demand in data:
                d = sim.dispatch(p, demand, sim.Params(hydro_factor=factor, **kw))
                m = sim.metrics(d)
                rows.append({
                    "Szenario": name,
                    "Hydro_Faktor": factor,
                    "Jahr": year,
                    "EENS_TWh": m["Lastabwurf (TWh)"],
                    "LOLE_h": m["Stunden mit Lastabwurf"],
                    "Max_Lastabwurf_GW": m["Max. Lastabwurf (GW)"],
                    "Hydro_Erzeugung_TWh": m["Erzeugung must-run (TWh)"],
                })
    df = pd.DataFrame(rows)
    df.round(3).to_csv(HERE / "hydro_sensitivitaet.csv", index=False)

    g = df.groupby(["Szenario", "Hydro_Faktor"], sort=True)
    summary = pd.DataFrame({
        "EENS_mittel_TWh": g["EENS_TWh"].mean(),
        "EENS_max_TWh": g["EENS_TWh"].max(),
        "LOLE_mittel_h": g["LOLE_h"].mean(),
        "LOLE_max_h": g["LOLE_h"].max(),
        "Jahre_unter_3h": g["LOLE_h"].apply(lambda x: int((x <= 3).sum())),
        "Jahre": g["Jahr"].count(),
    })
    summary.round(2).to_csv(HERE / "hydro_summary.csv")
    lines = ["# Hydro-Klimasensitivität", "",
             f"Jahre: {years[0]}–{years[-1]} ({len(years)}); 48 TWh Basishydrologie.", "",
             "| Szenario | Hydro-Faktor | EENS mean | EENS max | LOLE mean | LOLE max | Jahre ≤ 3 h |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for (name, factor), r in summary.iterrows():
        lines.append(f"| {name} | {factor:.1f} | {r.EENS_mittel_TWh:.2f} | {r.EENS_max_TWh:.2f} | "
                     f"{r.LOLE_mittel_h:.0f} | {r.LOLE_max_h:.0f} | "
                     f"{int(r.Jahre_unter_3h)}/{int(r.Jahre)} |")
    lines += ["", "Faktor 0,9 entspricht −4,8 TWh; Faktor 0,8 ist das Dürre-Szenario."]
    (HERE / "hydro_sensitivitaet.md").write_text("\n".join(lines) + "\n")

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    for name in SCENARIOS:
        ss = summary.loc[name]
        ax.plot(ss.index, ss["LOLE_max_h"], marker="o", label=f"{name} max")
        ax.plot(ss.index, ss["LOLE_mittel_h"], marker="o", ls="--",
                label=f"{name} Mittel")
    ax.axhline(3, color="#c0504d", ls="--", lw=1.2, label="3 h/a")
    ax.set_xlabel("Hydro-Faktor (1,0 = 48 TWh)")
    ax.set_ylabel("LOLE (h/a)")
    ax.set_title("Hydro-Klimasensitivität über 30 Jahre", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "folie_hydro_sensitivitaet.png", dpi=180)
    fig.savefig(FIG / "folie_hydro_sensitivitaet.svg")
    plt.close(fig)
    print(summary.round(1).to_string())
    print("Geschrieben:", HERE / "hydro_sensitivitaet.csv")


if __name__ == "__main__":
    main()
