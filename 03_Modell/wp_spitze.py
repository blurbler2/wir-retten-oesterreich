#!/usr/bin/env python3
"""WP-Kältespitze: COP(T)-abhängige Wärmepumpenlast über ERA5-Jahre.

Erzeugt wp_spitze.csv (pro Jahr) und abbildungen/folie_wp_kaeltespitze.png.
Aufruf: uv run python 03_Modell/wp_spitze.py --jahre 1995-2024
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

HERE = Path(__file__).resolve().parent
FIG = HERE / "abbildungen"


def run_year(year: int) -> tuple[dict, pd.DataFrame]:
    weather = sim.fetch_weather(year)
    p = sim.build_profiles(weather)
    demand = sim.build_demand(p)
    wp = sim.wp_electric_load(p)
    prm = sim.Params(import_cap_gw=12.0,
                     reserve_gw=float(sim.H["reserve_gw"]), h2_twh=3.0)
    d = sim.dispatch(p, demand, prm)
    i = int(wp.idxmax())
    j = int(p["temp"].idxmin())
    row = {
        "Jahr": year,
        "WP_max_GW": float(wp.loc[i]),
        "Temp_bei_WP_max_C": float(p.loc[i, "temp"]),
        "Last_bei_WP_max_GW": float(d.loc[i, "demand"]),
        "Residuallast_bei_WP_max_GW": float(d.loc[i, "residual"]),
        "Min_Temp_C": float(p.loc[j, "temp"]),
        "WP_bei_Min_Temp_GW": float(wp.loc[j]),
        "Lastabwurf_TWh": float(d["unmet"].sum() / 1000),
    }
    frame = pd.DataFrame({
        "time": p["time"],
        "temp": p["temp"],
        "wp_gw": wp,
        "demand_gw": demand,
    })
    return row, frame


def make_chart(frames: list[pd.DataFrame]) -> None:
    allf = pd.concat(frames, ignore_index=True)
    fig, ax = plt.subplots(figsize=(9.2, 4.8))
    ax.scatter(allf["temp"], allf["wp_gw"], s=4, alpha=0.06, color="#2f6f9f",
               edgecolors="none", label="Stunden 1995–2024")
    bins = np.arange(np.floor(allf.temp.min()), 21, 1.0)
    centers = (bins[:-1] + bins[1:]) / 2
    med = [allf.loc[(allf.temp >= a) & (allf.temp < b), "wp_gw"].median()
           for a, b in zip(bins[:-1], bins[1:])]
    ax.plot(centers, med, color="#111111", lw=2, label="Median je °C")
    # drei kälteste Tage (Tagesminimum) markieren
    allf["day"] = allf["time"].dt.floor("D")
    daily = allf.groupby("day").agg(temp=("temp", "min"), wp=("wp_gw", "max"))
    cold = daily.nsmallest(3, "temp")
    ax.scatter(cold["temp"], cold["wp"], s=70, color="#c0504d", zorder=5,
               label="3 kälteste Tage")
    for day, r in cold.iterrows():
        ax.annotate(f"{day:%d.%m.%Y}\n{r.temp:.1f} °C", (r.temp, r.wp),
                    textcoords="offset points", xytext=(7, 7), fontsize=7)
    ax.axhline(float(sim.H["wp_peak_gw"]), color="#c0504d", ls="--", lw=1,
               label=f"Hybrid-Designspitze {sim.H['wp_peak_gw']:.0f} GW")
    ax.set_xlabel("Außentemperatur (°C)")
    ax.set_ylabel("Wärmepumpen-Stromlast (GW)")
    ax.set_title("Wärmepumpenlast vs. Temperatur: COP(T) und Kältespitze",
                 loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "folie_wp_kaeltespitze.png", dpi=180)
    fig.savefig(FIG / "folie_wp_kaeltespitze.svg")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jahre", default="1995-2024")
    args = parser.parse_args()
    years = sim.parse_years(args.jahre)
    rows, frames = [], []
    for year in years:
        row, frame = run_year(year)
        rows.append(row)
        frames.append(frame)
        print(f"{year}: WP max {row['WP_max_GW']:.1f} GW bei "
              f"{row['Temp_bei_WP_max_C']:.1f} °C")
    df = pd.DataFrame(rows)
    df.to_csv(HERE / "wp_spitze.csv", index=False)
    make_chart(frames)
    lines = ["# WP-Kältespitze (COP(T))", "",
             f"Jahre: {years[0]}–{years[-1]} ({len(years)}).", "",
             "| Jahr | WP max (GW) | Temp bei max (°C) | Residuallast (GW) | Min. Temp (°C) |",
             "|---:|---:|---:|---:|---:|"]
    for _, r in df.iterrows():
        lines.append(f"| {int(r.Jahr)} | {r.WP_max_GW:.2f} | {r.Temp_bei_WP_max_C:.1f} | "
                     f"{r.Residuallast_bei_WP_max_GW:.2f} | {r.Min_Temp_C:.1f} |")
    (HERE / "wp_spitze.md").write_text("\n".join(lines) + "\n")
    print("Geschrieben:", HERE / "wp_spitze.csv", FIG / "folie_wp_kaeltespitze.png")


if __name__ == "__main__":
    main()
