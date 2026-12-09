#!/usr/bin/env python3
"""
Zusatzgrafiken: Exergie der Raumwärme und Demand-Response-Vergleich.

Erzeugt:
  abbildungen/exergie_raumwaerme.png/.svg
  abbildungen/dr_vergleich.png/.svg

Aufruf: python3 zusatzgrafiken.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FIG = HERE / "abbildungen"
FIG.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.edgecolor": "#888888", "axes.labelcolor": "#333333",
    "text.color": "#222222", "xtick.color": "#444444", "ytick.color": "#444444",
    "figure.facecolor": "white", "axes.facecolor": "white",
})

T0 = 293.15  # 20 °C


def exergy_chart() -> None:
    temps = [294.15, 308.15, 328.15, 363.15, 2173.15]
    labels = ["21 °C\nRaum", "35 °C\nFußboden", "55 °C\nHeizkörper",
              "90 °C\nFernwärme", "1.900 °C\nGasflamme"]
    frac = [100 * (1 - T0 / t) for t in temps]
    colors = ["#9ecae1", "#6baed6", "#4292c6", "#2171b5", "#cb181d"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3),
                                   gridspec_kw={"width_ratios": [1.55, 1]})
    y = np.arange(len(labels))
    bars = ax1.barh(y, frac, color=colors, height=0.62)
    ax1.set_yticks(y, labels)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 95)
    ax1.set_xlabel("Exergieanteil der Wärme (%)")
    ax1.set_title("Wärme ist nicht gleich Wärme", loc="left", fontsize=11)
    for b, v in zip(bars, frac):
        ax1.text(v + 1.5, b.get_y() + b.get_height() / 2,
                 f"{v:.1f} %".replace(".", ","), va="center", fontsize=9)
    ax1.spines[["top", "right"]].set_visible(False)

    labels2 = ["Gasheizung", "Direktstrom", "Wärmepumpe\n(COP 3,5)"]
    eff = [4.9, 4.9, 4.9 * 3.5]
    colors2 = ["#cb181d", "#cb181d", "#2ca25f"]
    bars2 = ax2.bar(labels2, eff, color=colors2, width=0.55)
    ax2.set_ylim(0, 21)
    ax2.set_ylabel("Exergieeffizienz (%)")
    ax2.set_title("Was am Ende ankommt", loc="left", fontsize=11)
    for b, v in zip(bars2, eff):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.5,
                 f"{v:.1f} %".replace(".", ","), ha="center", fontsize=9)
    ax2.annotate("3,5× besser", xy=(2, 17.2), xytext=(1.15, 19.5),
                 fontsize=9, color="#2ca25f",
                 arrowprops=dict(arrowstyle="->", color="#2ca25f", lw=1))
    ax2.spines[["top", "right"]].set_visible(False)

    fig.suptitle("Raumwärme: 86,5 % Exergie rein, 4,9 % raus",
                 x=0.01, ha="left", fontsize=13)
    fig.text(0.01, 0.01, "Ex = Q(1 − T₀/T), T₀ = 20 °C; Wärmepumpe COP 3,5.",
             fontsize=8, color="#666666")
    fig.tight_layout()
    fig.savefig(FIG / "exergie_raumwaerme.png", dpi=170)
    fig.savefig(FIG / "exergie_raumwaerme.svg")
    plt.close(fig)


def dr_chart() -> None:
    csv = HERE / "stunden_ergebnisse.csv"
    df = pd.read_csv(csv).set_index("Szenario")

    def v(name, col):
        return float(df.loc[name, col])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2),
                                   gridspec_kw={"width_ratios": [1.25, 1]})
    groups = ["9 GW Import", "2 GW Import"]
    ohne = [v("A Europa hilft (9 GW)", "Lastabwurf (TWh)"),
            v("B Europa knapp (2 GW)", "Lastabwurf (TWh)")]
    mit = [v("A2 9 GW + DR", "Lastabwurf (TWh)"),
           v("B2 2 GW + DR", "Lastabwurf (TWh)")]
    x = np.arange(len(groups))
    w = 0.36
    ax1.bar(x - w / 2, ohne, w, color="#c0504d", label="ohne DR")
    ax1.bar(x + w / 2, mit, w, color="#2f6f9f", label="mit DR (3 GW / 24 GWh)")
    ax1.axhline(v("H 15 GW Import", "Lastabwurf (TWh)"), color="#2ca25f",
                ls="--", lw=1.2, label="15 GW Import")
    ax1.set_xticks(x, groups)
    ax1.set_ylabel("Lastabwurf (TWh/a)")
    ax1.set_title("DR senkt den Lastabwurf kaum", loc="left", fontsize=11)
    ax1.legend(frameon=False, fontsize=8)
    ax1.set_ylim(0, 17)
    for i, (a, b) in enumerate(zip(ohne, mit)):
        ax1.text(i - w / 2, a + 0.3, f"{a:.1f}".replace(".", ","), ha="center", fontsize=8)
        ax1.text(i + w / 2, b + 0.3, f"{b:.1f}".replace(".", ","), ha="center", fontsize=8)
    ax1.spines[["top", "right"]].set_visible(False)

    labels = ["24 GWh", "100 GWh"]
    shifted = [v("A2 9 GW + DR", "DR-Entlastung (TWh)"),
               v("N 9 GW + DR 100 GWh", "DR-Entlastung (TWh)")]
    reduced = [v("A Europa hilft (9 GW)", "Lastabwurf (TWh)") - v("A2 9 GW + DR", "Lastabwurf (TWh)"),
               v("A Europa hilft (9 GW)", "Lastabwurf (TWh)") - v("N 9 GW + DR 100 GWh", "Lastabwurf (TWh)")]
    x2 = np.arange(len(labels))
    ax2.bar(x2 - w / 2, shifted, w, color="#2f6f9f", label="verschobene Last")
    ax2.bar(x2 + w / 2, reduced, w, color="#c9a227", label="weniger Lastabwurf")
    ax2.set_xticks(x2, labels)
    ax2.set_ylabel("TWh/a")
    ax2.set_title("DR verschiebt Last, nicht Energie", loc="left", fontsize=11)
    ax2.legend(frameon=False, fontsize=8)
    ax2.set_ylim(0, 0.45)
    for i, (a, b) in enumerate(zip(shifted, reduced)):
        ax2.text(i - w / 2, a + 0.01, f"{a:.2f}".replace(".", ","), ha="center", fontsize=8)
        ax2.text(i + w / 2, b + 0.01, f"{b:.2f}".replace(".", ","), ha="center", fontsize=8)
    ax2.spines[["top", "right"]].set_visible(False)

    fig.suptitle("Demand Response: Peak-Shaving, kein Winterreserve-Ersatz",
                 x=0.01, ha="left", fontsize=12)
    fig.tight_layout()
    fig.savefig(FIG / "dr_vergleich.png", dpi=170)
    fig.savefig(FIG / "dr_vergleich.svg")
    plt.close(fig)


if __name__ == "__main__":
    exergy_chart()
    dr_chart()
    print("Geschrieben:", FIG)
