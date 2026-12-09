#!/usr/bin/env python3
"""Erzeugt dashboard/data.json für das statische GitHub-Pages-Dashboard.

Grid: PV 31/38/45 TWh, Wind 24/28/32 TWh, Kuppel 9/12/15 GW,
Reserve 0/3/6 GW, H₂-Speicher 1,5/3,0 TWh; 30 ERA5-Jahre.
Aufruf: uv run python 03_Modell/dashboard_data.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stundensimulation as sim  # noqa: E402
from adaequanz_analyse import load_years  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dashboard" / "data.json"
GRID = {
    "pv": [31.0, 38.0, 45.0],
    "wind": [24.0, 28.0, 32.0],
    "import": [9.0, 12.0, 15.0],
    "reserve": [0.0, 3.0, 6.0],
    "h2": [1.5, 3.0],
}


def main() -> None:
    years = list(range(1995, 2025))
    data = load_years(years)
    results = []
    total = (len(GRID["pv"]) * len(GRID["wind"]) * len(GRID["import"])
             * len(GRID["reserve"]) * len(GRID["h2"]))
    i = 0
    for pv in GRID["pv"]:
        for wind in GRID["wind"]:
            for imp in GRID["import"]:
                for res in GRID["reserve"]:
                    for h2 in GRID["h2"]:
                        i += 1
                        per_year = []
                        for year, p, demand in data:
                            d = sim.dispatch(p, demand, sim.Params(
                                pv_twh=pv, wind_twh=wind,
                                import_cap_gw=imp, reserve_gw=res,
                                h2_twh=h2))
                            m = sim.metrics(d)
                            per_year.append({
                                "year": year,
                                "lole": round(m["Stunden mit Lastabwurf"], 1),
                                "eens": round(m["Lastabwurf (TWh)"], 3),
                                "net": round(m["Nettoimport (TWh)"], 2),
                            })
                        loles = [x["lole"] for x in per_year]
                        eens = [x["eens"] for x in per_year]
                        results.append({
                            "pv": pv, "wind": wind, "import": imp,
                            "reserve": res, "h2": h2,
                            "lole_mean": round(sum(loles) / len(loles), 1),
                            "lole_max": max(loles),
                            "eens_max": max(eens),
                            "years_ok": sum(1 for x in loles if x <= 3),
                            "net_mean": round(sum(x["net"] for x in per_year)
                                             / len(per_year), 2),
                            "years": per_year,
                        })
                        if i % 10 == 0:
                            print(f"{i}/{total}")
    payload = {
        "meta": {
            "title": "Österreich 2050 — Adäquanz-Dashboard",
            "years": "1995–2024",
            "threshold_h": 3,
            "source": "ERA5 2024, 9 Standorte; Modell v2.2",
            "note": "Exakte Grid-Punkte, keine Interpolation. H₂ = Speicher, nicht Jahresbedarf.",
        },
        "grid": GRID,
        "results": results,
    }
    OUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print("Geschrieben:", OUT, f"({OUT.stat().st_size/1e6:.1f} MB)")


if __name__ == "__main__":
    main()
