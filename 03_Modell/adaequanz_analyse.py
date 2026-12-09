#!/usr/bin/env python3
"""30-Jahre-Adäquanz: LOLE/EENS-Verteilung und Reserve-Sweep.

Aufruf: uv run python 03_Modell/adaequanz_analyse.py --jahre 1995-2024
Erzeugt: reserve_sweep.csv, reserve_summary.csv, adaequanz_verteilung.md,
         abbildungen/folie_lole_30a.png, folie_eens_30a.png, folie_reserve.png.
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
THRESHOLD_H = 3.0


def load_years(years: list[int]):
    out = []
    for year in years:
        weather = sim.fetch_weather(year)
        p = sim.build_profiles(weather)
        demand = sim.build_demand(p)
        out.append((year, p, demand))
    return out


def reserve_sweep(years, import_gw: float = 12.0,
                  reserve_max: int = 10, h2_twh: float = 3.0) -> pd.DataFrame:
    data = load_years(years)
    rows = []
    for reserve in range(0, reserve_max + 1):
        for year, p, demand in data:
            d = sim.dispatch(p, demand, sim.Params(
                import_cap_gw=import_gw, reserve_gw=float(reserve),
                h2_twh=h2_twh))
            m = sim.metrics(d)
            rows.append({
                "Reserve_GW": reserve,
                "Jahr": year,
                "EENS_TWh": m["Lastabwurf (TWh)"],
                "LOLE_h": m["Stunden mit Lastabwurf"],
                "Max_Lastabwurf_GW": m["Max. Lastabwurf (GW)"],
                "Import_TWh": m["Importe (TWh)"],
                "Nettoimport_TWh": m["Nettoimport (TWh)"],
            })
    return pd.DataFrame(rows)


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    g = df.groupby("Reserve_GW", sort=True)
    s = pd.DataFrame({
        "EENS_mittel_TWh": g["EENS_TWh"].mean(),
        "EENS_p95_TWh": g["EENS_TWh"].quantile(0.95),
        "EENS_max_TWh": g["EENS_TWh"].max(),
        "LOLE_mittel_h": g["LOLE_h"].mean(),
        "LOLE_p95_h": g["LOLE_h"].quantile(0.95),
        "LOLE_max_h": g["LOLE_h"].max(),
        "Jahre_unter_3h": g["LOLE_h"].apply(lambda x: int((x <= THRESHOLD_H).sum())),
        "Jahre": g["Jahr"].count(),
    })
    return s


def charts(df: pd.DataFrame, summary: pd.DataFrame) -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.edgecolor": "#888888", "axes.labelcolor": "#333333",
        "text.color": "#222222", "xtick.color": "#444444", "ytick.color": "#444444",
        "figure.facecolor": "white", "axes.facecolor": "white",
    })
    # LOLE-Verteilung der bestehenden Szenarien
    ad = pd.read_csv(HERE / "adaequanz_30a.csv")
    order = ["C Autarkie (0 GW)", "B Europa knapp (2 GW)", "A Europa hilft (9 GW)",
             "I 3 TWh H2", "H 15 GW Import", "J 15 GW + 3 TWh H2",
             "R 9 GW + 6 GW Reserve", "S 12 GW + 6 GW Reserve"]
    order = [x for x in order if x in set(ad["Szenario"])]
    pivot = ad.pivot(index="Jahr", columns="Szenario", values="Stunden mit Lastabwurf")[order]
    fig, ax = plt.subplots(figsize=(10.5, 4.6))
    data = [pivot[c].dropna().values for c in order]
    kw = dict(showfliers=False, patch_artist=True,
              boxprops=dict(facecolor="#dbe8ef", edgecolor="#2f6f9f"),
              medianprops=dict(color="#c0504d", lw=2))
    try:
        ax.boxplot(data, tick_labels=order, **kw)
    except TypeError:  # Matplotlib < 3.9
        ax.boxplot(data, labels=order, **kw)
    ax.axhline(THRESHOLD_H, color="#c0504d", ls="--", lw=1.2,
               label=f"Standard: {THRESHOLD_H:.0f} h/a")
    ax.set_ylabel("LOLE (h/a)")
    ax.set_title("30 ERA5-Jahre: LOLE-Verteilung je Szenario", loc="left", fontsize=11)
    ax.tick_params(axis="x", rotation=20)
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "folie_lole_30a.png", dpi=180)
    fig.savefig(FIG / "folie_lole_30a.svg")
    plt.close(fig)

    # EENS-Verteilung
    pivot_e = ad.pivot(index="Jahr", columns="Szenario", values="Lastabwurf (TWh)")[order]
    fig, ax = plt.subplots(figsize=(10.5, 4.6))
    data = [pivot_e[c].dropna().values for c in order]
    kw = dict(showfliers=False, patch_artist=True,
              boxprops=dict(facecolor="#e8f0df", edgecolor="#5c8a3c"),
              medianprops=dict(color="#c0504d", lw=2))
    try:
        ax.boxplot(data, tick_labels=order, **kw)
    except TypeError:
        ax.boxplot(data, labels=order, **kw)
    ax.set_ylabel("EENS (TWh/a)")
    ax.set_title("30 ERA5-Jahre: EENS-Verteilung je Szenario", loc="left", fontsize=11)
    ax.tick_params(axis="x", rotation=20)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "folie_eens_30a.png", dpi=180)
    fig.savefig(FIG / "folie_eens_30a.svg")
    plt.close(fig)

    # Reserve-Sweep
    fig, ax = plt.subplots(figsize=(8.8, 4.4))
    ax.plot(summary.index, summary["LOLE_max_h"], marker="o", color="#2f6f9f",
            label="LOLE Maximum")
    ax.plot(summary.index, summary["LOLE_mittel_h"], marker="o", color="#5c8a3c",
            label="LOLE Mittel")
    ax.axhline(THRESHOLD_H, color="#c0504d", ls="--", lw=1.2,
               label=f"{THRESHOLD_H:.0f} h/a")
    need = summary.index[summary["LOLE_max_h"] <= THRESHOLD_H]
    if len(need):
        r = int(need[0])
        ax.axvline(r, color="#c0504d", ls=":", lw=1)
        ax.annotate(f"minimum {r} GW", (r, THRESHOLD_H), xytext=(8, 14),
                    textcoords="offset points", fontsize=9, color="#c0504d")
    ax.set_xlabel("Inländische Reserve (GW), 12 GW Kuppelkapazität")
    ax.set_ylabel("LOLE (h/a)")
    ax.set_title("Reserve-Sweep: 30 Jahre, Standard 3 h/a", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "folie_reserve.png", dpi=180)
    fig.savefig(FIG / "folie_reserve.svg")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jahre", default="1995-2024")
    parser.add_argument("--reserve-max", type=int, default=10)
    parser.add_argument("--import-gw", type=float, default=12.0)
    args = parser.parse_args()
    years = sim.parse_years(args.jahre)
    df = reserve_sweep(years, import_gw=args.import_gw,
                       reserve_max=args.reserve_max)
    summary = summarize(df)
    df.round(3).to_csv(HERE / "reserve_sweep.csv", index=False)
    summary.round(3).to_csv(HERE / "reserve_summary.csv")
    need = summary.index[summary["LOLE_max_h"] <= THRESHOLD_H]
    min_reserve = int(need[0]) if len(need) else None
    lines = ["# 30-Jahre-Adäquanz und Reserve", "",
             f"Jahre: {years[0]}–{years[-1]} ({len(years)}), "
             f"{args.import_gw:.0f} GW Kuppelkapazität, 3 TWh H₂.", "",
             "| Reserve GW | EENS mean | EENS p95 | EENS max | LOLE mean | LOLE p95 | LOLE max | Jahre ≤ 3 h |",
             "|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r, row in summary.iterrows():
        lines.append(f"| {int(r)} | {row.EENS_mittel_TWh:.2f} | {row.EENS_p95_TWh:.2f} | "
                     f"{row.EENS_max_TWh:.2f} | {row.LOLE_mittel_h:.0f} | "
                     f"{row.LOLE_p95_h:.0f} | {row.LOLE_max_h:.0f} | "
                     f"{int(row.Jahre_unter_3h)}/{int(row.Jahre)} |")
    lines += ["", f"**Minimum Reserve:** {min_reserve if min_reserve is not None else '> ' + str(args.reserve_max)} GW "
              f"für LOLE ≤ {THRESHOLD_H:.0f} h in allen {len(years)} Jahren."]
    (HERE / "adaequanz_verteilung.md").write_text("\n".join(lines) + "\n")
    charts(df, summary)
    print(summary.round(1).to_string())
    print(f"\nMinimum Reserve: {min_reserve} GW")
    print("Geschrieben:", HERE / "reserve_sweep.csv", HERE / "adaequanz_verteilung.md")


if __name__ == "__main__":
    main()
