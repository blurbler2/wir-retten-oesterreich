#!/usr/bin/env python3
"""
Stündliche Dunkelflaute-Simulation 2050
=======================================

Warum?
------
Das Monatsmodell zeigt eine Winterlücke von 23 TWh. Es mittelt aber über
30 Tage. Eine Dunkelflaute von 10–14 Tagen kann die stündliche Lücke viel
größer machen. Diese Simulation prüft die Physik mit echten Wetterdaten
(Open-Meteo/ERA5, 1995–2024) und einem synthetischen, auf Jahreswerte
kalibrierten Lastprofil.

Daten:
  - 9 österreichische Standorte, stündlich: Temperatur, Globalstrahlung,
    Windgeschwindigkeit 100 m (Open-Meteo Archive API, ERA5).
  - PV: GHI × Performance Ratio, auf 38 TWh/a und 36,2 GW kalibriert.
  - Wind: generische Leistungskurve, auf 28 TWh/a und 12,2 GW kalibriert.
  - Laufwasser/Speicherwasser: Saisonprofil, auf 48 TWh/a kalibriert.
  - Last: Temperatur + Tagesgang + Industrie + E-Autos, auf 117,4 TWh/a
    fixe Last kalibriert; dazu 13,8 TWh/a flexible Elektrolyse.

Dispatch:
  Must-run (Wind, PV, Laufwasser, Biomasse, Abfall, Gas-CHP) → Speicherhydro
  → Batterien → H₂-Reserve → Importe → Reserve → Lastabwurf. Überschuss →
  Batterie → DR → Elektrolyse → Export → Abregelung. Die Elektrolyse ist eine
  flexible Senke (max. 3,9 GW, Jahresziel 13,8 TWh), zuerst Überschuss, dann
  Netzbezug in Schwachlast. Der H₂-Speicher ist strategische Reserve und wird
  nicht zusätzlich aus Überschuss geladen.

Szenarien:
  A  Europa hilft: 9 GW Import, 1,5 TWh H₂-Reserve
  B  Europa ist selbst knapp: 2 GW Import
  C  Autarkie: 0 GW Import
  D  Kein H₂: 9 GW Import, 0 TWh H₂
  E  Weniger PV/Wind: 31/24 TWh, 9 GW Import
  H  15 GW Import; J 15 GW + 3 TWh H₂
  R  9 GW + 6 GW Reserve; S 12 GW + 6 GW Reserve (0 Lastabwurf)

Aufruf: python3 stundensimulation.py [--jahre 1995-2024]
Erzeugt: data/stunden_2024.csv + data/wetter_*.parquet (Cache),
         stunden_ergebnisse.csv/.md, adaequanz_30a.csv/-summary.csv,
         abbildungen/stunden_*.png/svg
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
FIG = HERE / "abbildungen"
DATA.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)
ANN = yaml.safe_load((HERE / "annahmen.yaml").read_text(encoding="utf-8"))
H = ANN["hourly"]

# Fixe Last ohne Elektrolyse: 131,2 TWh Gesamtnachfrage minus 13,8 TWh
# Elektrolyse-Strom. Die Elektrolyse läuft als flexible Senke (siehe dispatch).
FIXED_DEMAND_TWH = float(H["fixed_demand_twh"])
ELECTROLYSIS_TWH = float(H["electrolysis_twh"])
ELECTROLYSIS_GW = float(H["electrolysis_gw"])

# ---------------------------------------------------------------------------
# 1. Wetterdaten
# ---------------------------------------------------------------------------

SITES = [
    ("Wien", 48.21, 16.37, 0.22),
    ("St. Pölten", 48.20, 15.63, 0.07),
    ("Eisenstadt", 47.85, 16.52, 0.04),
    ("Linz", 48.31, 14.29, 0.12),
    ("Salzburg", 47.81, 13.05, 0.08),
    ("Graz", 47.07, 15.44, 0.12),
    ("Klagenfurt", 46.62, 14.31, 0.06),
    ("Innsbruck", 47.27, 11.40, 0.09),
    ("Bregenz", 47.50, 9.75, 0.05),
]


def fetch_weather(year: int = 2024) -> pd.DataFrame:
    """ERA5-Stundendaten für ein Jahr, 9 Standorte. Cache: Parquet; die
    bestehende 2024-CSV bleibt als Legacy-Cache lesbar."""
    parquet = DATA / f"wetter_{year}.parquet"
    if parquet.exists():
        return pd.read_parquet(parquet)
    legacy = DATA / f"stunden_{year}.csv"
    if legacy.exists():
        return pd.read_csv(legacy, parse_dates=["time"])

    lats = ",".join(str(s[1]) for s in SITES)
    lons = ",".join(str(s[2]) for s in SITES)
    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={lats}&longitude={lons}"
        f"&start_date={year}-01-01&end_date={year}-12-31"
        "&hourly=temperature_2m,shortwave_radiation,wind_speed_100m"
        "&timezone=UTC"
    )
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                data = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 5:
                raise
            wait = 10 * attempt
            print(f"  {year}: HTTP 429, warte {wait}s (Versuch {attempt}/5)")
            time.sleep(wait)

    frames = []
    for (name, _, _, w), d in zip(SITES, data):
        h = d["hourly"]
        frames.append(pd.DataFrame({
            "time": pd.to_datetime(h["time"]),
            f"temp_{name}": h["temperature_2m"],
            f"ghi_{name}": h["shortwave_radiation"],
            f"wind_{name}": np.array(h["wind_speed_100m"], dtype=float) / 3.6,
        }))
    df = frames[0]
    for f in frames[1:]:
        df = df.merge(f, on="time", how="inner")
    df.to_parquet(parquet, index=False)
    return df


def build_profiles(df: pd.DataFrame) -> pd.DataFrame:
    w = np.array([s[3] for s in SITES])
    w = w / w.sum()
    out = pd.DataFrame({"time": df["time"]})
    out["temp"] = sum(df[f"temp_{s[0]}"] * wi for s, wi in zip(SITES, w))
    ghi = sum(df[f"ghi_{s[0]}"] * wi for s, wi in zip(SITES, w))
    out["ghi"] = ghi

    # PV: GHI -> AC, Performance Ratio 0,85, auf 38 TWh / 36,2 GW kalibrieren
    pv = np.clip(ghi / 1000 * 0.85, 0, None)
    pv = pv / pv.mean() * (float(H["pv_twh"]) / float(H["pv_gw"]) / 8.784)
    out["pv_cf"] = np.clip(pv, 0, 0.95)

    # Wind: Leistungskurve je Standort, dann gewichtet
    def power_curve(v):
        v = np.asarray(v, dtype=float)
        cf = np.zeros_like(v)
        m = (v >= 3) & (v < 12)
        cf[m] = (v[m] ** 3 - 3 ** 3) / (12 ** 3 - 3 ** 3)
        cf[(v >= 12) & (v < 25)] = 1.0
        return cf

    wind = sum(power_curve(df[f"wind_{s[0]}"]) * wi for s, wi in zip(SITES, w))
    wind = wind / wind.mean() * (float(H["wind_twh"]) / float(H["wind_gw"]) / 8.784)
    out["wind_cf"] = np.clip(wind, 0, 1)

    # Saisonprofil Wasser (relativ, Summe 12)
    month = out["time"].dt.month.to_numpy()
    hydro_month = np.array([0.72, 0.72, 0.82, 1.00, 1.20, 1.35,
                            1.32, 1.18, 1.02, 0.88, 0.78, 0.72])
    hydro = hydro_month[month - 1]
    rng = np.random.default_rng(42)
    noise = np.ones(len(out))
    for i in range(1, len(noise)):
        noise[i] = 0.85 * noise[i - 1] + 0.15 * rng.lognormal(0, 0.12)
    hydro = hydro * noise
    hydro = hydro / hydro.mean() * (float(H["hydro_twh"]) / 8.784)   # GW
    out["hydro_gw"] = hydro
    out["hydro_ror_gw"] = 0.70 * hydro
    out["hydro_storage_gw"] = 0.30 * hydro
    return out


# ---------------------------------------------------------------------------
# 2. Lastprofil
# ---------------------------------------------------------------------------

def wp_cop(temp_c: np.ndarray | float, vorlauf_c: float = None) -> np.ndarray:
    """Carnot-Gütegrad-Modell für Luft-Wasser-Wärmepumpen.

    COP = 0,45 × (T_vorlauf + 273,15) / max(T_vorlauf − T_außen, 10 K),
    gedeckelt auf [1, cop_max]. Unter heizstab_below_c läuft der Heizstab
    (COP = 1). Defaults kommen aus annahmen.yaml.
    """
    t = np.asarray(temp_c, dtype=float)
    if vorlauf_c is None:
        vorlauf_c = float(H["cop_vorlauf_c"])
    guete = float(H["cop_guetegrad"])
    cop_max = float(H["cop_max"])
    heizstab = float(H["heizstab_below_c"])
    cop = guete * (vorlauf_c + 273.15) / np.maximum(vorlauf_c - t, 10.0)
    cop = np.where(t < heizstab, 1.0, cop)
    return np.clip(cop, 1.0, cop_max)


def wp_electric_load(p: pd.DataFrame) -> pd.Series:
    """WP-Stromlast in GW: thermische Heizlast / COP(T), auf 28 TWh/a
    elektrisch kalibriert. Die Kalibrierung hält die Jahresmenge vergleichbar,
    verändert aber die Stundenform (Kältespitze)."""
    temp = p["temp"].to_numpy()
    heat_shape = np.clip(15.0 - temp, 0, None)
    cop = wp_cop(temp)
    load = heat_shape / cop
    if load.mean() <= 0:
        return pd.Series(np.zeros(len(p)), index=p.index)
    load = load / load.mean() * (float(H["heat_twh"]) / 8.784)
    # Hybrid-Backup: oberhalb der Designspitze übernimmt ein Kessel, nicht
    # das Stromnetz. Ohne diesen Cap würde die naive COP(T)-Kurve bei
    # -20 °C eine unrealistische 50-GW-Spitze erzeugen.
    load = np.minimum(load, float(H["wp_peak_gw"]))
    return pd.Series(load, index=p.index)


def build_demand(p: pd.DataFrame, total_twh: float = FIXED_DEMAND_TWH) -> pd.Series:
    n = len(p)
    h = p["time"].dt.hour.to_numpy()
    dow = p["time"].dt.day_of_week.to_numpy()
    temp = p["temp"].to_numpy()

    # Tagesgang: Nacht tief, Morgen/Abend hoch, Wochenende -8 %
    shape = np.array([0.78, 0.74, 0.72, 0.72, 0.74, 0.80,
                      0.90, 1.02, 1.08, 1.04, 1.00, 0.98,
                      0.98, 0.98, 0.99, 1.02, 1.08, 1.14,
                      1.16, 1.12, 1.04, 0.96, 0.88, 0.82])
    diurnal = shape[h]
    diurnal[dow >= 5] *= 0.92

    base = float(H["base_gw"]) * np.ones(n)
    heat = wp_electric_load(p).to_numpy()       # COP(T)-abhängig
    cool = np.clip(temp - 20.0, 0, None)
    cool = cool / max(cool.mean(), 1e-9) * (float(H["cool_twh"]) / 8.784)
    traffic = diurnal / diurnal.mean() * (float(H["traffic_twh"]) / 8.784)
    ev = np.ones(n)
    ev[(h >= 17) & (h <= 22)] = 2.2
    ev[(h >= 0) & (h <= 5)] = 0.4
    ev = ev / ev.mean() * (float(H["ev_twh"]) / 8.784)
    demand = base + heat + cool + traffic + ev
    demand = demand / demand.mean() * (total_twh / 8.784)   # GW
    return pd.Series(demand, index=p.index)

# ---------------------------------------------------------------------------
# 3. Dispatch
# ---------------------------------------------------------------------------

@dataclass
class Params:
    import_cap_gw: float = float(H["import_cap_gw"])
    export_cap_gw: float = float(H["export_cap_gw"])
    hydro_res_cap_twh: float = float(H["hydro_res_twh"])
    hydro_max_gw: float = float(H["hydro_max_gw"])
    hydro_factor: float = 1.0
    battery_gwh: float = float(H["battery_gwh"])
    battery_gw: float = float(H["battery_gw"])
    battery_eff: float = float(H["battery_eff"])
    h2_twh: float = float(H["h2_twh"])
    h2_ccgt_gw: float = float(H["h2_ccgt_gw"])
    h2_eff: float = float(H["h2_eff"])
    electrolyzer_gw: float = float(H["electrolysis_gw"])
    electrolyzer_eff: float = float(H["electrolysis_eff"])
    pv_twh: float = float(H["pv_twh"])
    wind_twh: float = float(H["wind_twh"])
    dr_gw: float = 0.0
    dr_gwh: float = 0.0
    dr_eff: float = float(H["dr_eff"])
    reserve_gw: float = 0.0
    ely_twh: float = ELECTROLYSIS_TWH
    ely_gw: float = ELECTROLYSIS_GW
    ely_netzbezug: bool = True
    ely_grid_threshold_gw: float = float(H["ely_grid_threshold_gw"])


def dispatch(p: pd.DataFrame, demand: pd.Series, prm: Params = Params()):
    n = len(p)
    wind = p["wind_cf"].to_numpy() / p["wind_cf"].mean() * (prm.wind_twh / 8.784)
    pv = p["pv_cf"].to_numpy() / p["pv_cf"].mean() * (prm.pv_twh / 8.784)
    ror = p["hydro_ror_gw"].to_numpy() * prm.hydro_factor
    bio = np.full(n, float(H["bio_twh"]) / 8.784)  # Biomasse+Abfall+Gas-CHP
    must = wind + pv + ror + bio
    residual = demand.to_numpy() - must

    hydro_in = p["hydro_storage_gw"].to_numpy() * prm.hydro_factor
    soc_h = 0.5 * prm.hydro_res_cap_twh * 1000       # GWh
    cap_h = prm.hydro_res_cap_twh * 1000
    soc_b = 0.5 * prm.battery_gwh
    cap_b = prm.battery_gwh
    soc_h2 = prm.h2_twh * 1000                       # GWh
    cap_h2 = prm.h2_twh * 1000
    soc_dr = 0.5 * prm.dr_gwh                        # GWh
    cap_dr = prm.dr_gwh

    imp = np.zeros(n)
    exp = np.zeros(n)
    unmet = np.zeros(n)
    curt = np.zeros(n)
    dis_h = np.zeros(n)
    dis_b = np.zeros(n)
    dis_h2 = np.zeros(n)
    dis_dr = np.zeros(n)
    chg_h = np.zeros(n)
    chg_b = np.zeros(n)
    chg_dr = np.zeros(n)
    reserve = np.zeros(n)
    ely = np.zeros(n)
    ely_remaining = prm.ely_twh * 1000.0          # GWh Elektrolyse-Strom
    soc_h_arr = np.zeros(n)
    soc_b_arr = np.zeros(n)
    soc_h2_arr = np.zeros(n)
    soc_dr_arr = np.zeros(n)

    for i in range(n):
        r = residual[i]
        # natürlicher Zufluss
        soc_h = min(cap_h, soc_h + hydro_in[i])
        if r > 0:
            d = min(r, soc_h, prm.hydro_max_gw)
            soc_h -= d
            dis_h[i] = d
            r -= d
        else:
            c = min(-r, prm.hydro_max_gw, cap_h - soc_h)
            soc_h += c
            chg_h[i] = c
            r += c

        if r > 0:
            d = min(r, soc_b * prm.battery_eff, prm.battery_gw)
            soc_b -= d / prm.battery_eff
            dis_b[i] = d
            r -= d
        else:
            c = min(-r, prm.battery_gw, (cap_b - soc_b) / prm.battery_eff)
            soc_b += c * prm.battery_eff
            chg_b[i] = c
            r += c

        # Demand Response: virtueller Speicher (Last verschieben, nicht abschalten)
        if prm.dr_gw > 0 and r > 0:
            d = min(r, soc_dr * prm.dr_eff, prm.dr_gw)
            soc_dr -= d / prm.dr_eff
            dis_dr[i] = d
            r -= d
        elif prm.dr_gw > 0 and r < 0:
            c = min(-r, prm.dr_gw, (cap_dr - soc_dr) / prm.dr_eff)
            soc_dr += c * prm.dr_eff
            chg_dr[i] = c
            r += c

        if r > 0 and prm.h2_twh > 0:
            d = min(r, soc_h2 * prm.h2_eff, prm.h2_ccgt_gw)
            soc_h2 -= d / prm.h2_eff
            dis_h2[i] = d
            r -= d
        # Kein zusätzliches Laden des H2-Speichers aus Überschuss: die
        # Elektrolyse ist bereits in der fixen Last (131,2 TWh) enthalten.

        # Flexible Elektrolyse: zuerst Überschuss, dann Netzbezug in
        # Schwachlaststunden (Residuallast < Schwellwert). Max. 3,9 GW,
        # Jahresziel 13,8 TWh. Kein zusätzliches H2-Speicherladen.
        if ely_remaining > 1e-9:
            if r < 0:
                x = min(-r, prm.ely_gw, ely_remaining)
                ely[i] = x
                ely_remaining -= x
                r += x
            elif prm.ely_netzbezug and r < prm.ely_grid_threshold_gw:
                x = min(prm.ely_grid_threshold_gw - r, prm.ely_gw,
                        ely_remaining)
                ely[i] = x
                ely_remaining -= x
                r += x

        if r > 0:
            imp[i] = min(r, prm.import_cap_gw)
            r -= imp[i]
            reserve[i] = min(r, prm.reserve_gw)
            r -= reserve[i]
            unmet[i] = max(0.0, r)
        else:
            exp[i] = min(-r, prm.export_cap_gw)
            curt[i] = max(0.0, -r - exp[i])

        soc_h_arr[i] = soc_h
        soc_b_arr[i] = soc_b
        soc_h2_arr[i] = soc_h2
        soc_dr_arr[i] = soc_dr

    return pd.DataFrame({
        "time": p["time"], "demand": demand.to_numpy(),
        "wind": wind, "pv": pv, "hydro_ror": ror, "bio": bio,
        "must": must, "residual": residual,
        "hydro": dis_h, "battery": dis_b, "h2": dis_h2,
        "hydro_charge": chg_h, "battery_charge": chg_b,
        "dr": dis_dr, "dr_charge": chg_dr,
        "import": imp, "reserve": reserve, "ely": ely,
        "export": exp, "curtail": curt, "unmet": unmet,
        "ely_remaining_gwh": ely_remaining,
        "soc_hydro": soc_h_arr, "soc_battery": soc_b_arr,
        "soc_h2": soc_h2_arr, "soc_dr": soc_dr_arr,
    })


def _runs(mask: np.ndarray) -> tuple[int, int]:
    events, longest, run = 0, 0, 0
    for x in mask:
        if x:
            run += 1
            longest = max(longest, run)
        else:
            if run > 0:
                events += 1
            run = 0
    if run > 0:
        events += 1
    return events, longest


def metrics(d: pd.DataFrame) -> dict[str, float]:
    n = len(d)
    cf = (d["wind"] / float(H["wind_gw"]) + d["pv"] / float(H["pv_gw"])) / 2.0
    low = (cf < 0.08).to_numpy()
    events24, longest24 = _runs(low & True)
    # nur Serien >= 24 h zählen
    def count_long(mask, min_len):
        e, l, run = 0, 0, 0
        for x in mask:
            if x:
                run += 1
                l = max(l, run)
            else:
                if run >= min_len:
                    e += 1
                run = 0
        if run >= min_len:
            e += 1
        return e, l
    events24, longest24 = count_long(low, 24)
    events48, longest48 = count_long(low, 48)

    high = (d["residual"] > 15.0).to_numpy()
    events_high, longest_high = count_long(high, 24)

    # schlimmste 7/14 Tage: Defizit nach Must-run, vor Flexibilität
    s = pd.Series(np.maximum(d["residual"], 0).to_numpy())
    worst7 = s.rolling(7 * 24).sum().max() / 1000
    worst14 = s.rolling(14 * 24).sum().max() / 1000
    return {
        "Last fix (TWh)": d["demand"].sum() / 1000,
        "Elektrolyse (TWh)": d["ely"].sum() / 1000,
        "Gesamtnachfrage (TWh)": (d["demand"].sum() + d["ely"].sum()) / 1000,
        "Elektrolyse-Rest (TWh)": d["ely_remaining_gwh"].iloc[-1] / 1000,
        "Erzeugung must-run (TWh)": d["must"].sum() / 1000,
        "Importe (TWh)": d["import"].sum() / 1000,
        "Reserve (TWh)": d["reserve"].sum() / 1000,
        "Exporte (TWh)": d["export"].sum() / 1000,
        "Nettoimport (TWh)": (d["import"].sum() - d["export"].sum()) / 1000,
        "Abregelung (TWh)": d["curtail"].sum() / 1000,
        "Lastabwurf (TWh)": d["unmet"].sum() / 1000,
        "Stunden mit Lastabwurf": int((d["unmet"] > 1e-6).sum()),
        "Max. Lastabwurf (GW)": d["unmet"].max(),
        "Max. Residuallast (GW)": d["residual"].max(),
        "Schlimmste 7 Tage Defizit (TWh)": worst7,
        "Schlimmste 14 Tage Defizit (TWh)": worst14,
        "Dunkelflauten >24 h (CF<8%)": events24,
        "Dunkelflauten >48 h (CF<8%)": events48,
        "Längste Dunkelflaute (h)": longest48,
        "Serien Residuallast >15 GW (>24h)": events_high,
        "Längste Serie >15 GW (h)": longest_high,
        "Min. Hydro-SOC (GWh)": max(0.0, d["soc_hydro"].min()),
        "Min. Batterie-SOC (GWh)": max(0.0, d["soc_battery"].min()),
        "Min. H2-SOC (GWh)": max(0.0, d["soc_h2"].min()),
        "H2-Strom (TWh)": d["h2"].sum() / 1000,
        "DR-Entlastung (TWh)": d["dr"].sum() / 1000,
        "DR-Ladung (TWh)": d["dr_charge"].sum() / 1000,
    }


def parse_years(spec: str) -> list[int]:
    """'2024' oder '1995-2024' oder '1995,2000,2024' -> Jahresliste."""
    spec = spec.strip()
    if "-" in spec:
        a, b = spec.split("-", 1)
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in spec.split(",") if x.strip()]


def main(years: list[int] | None = None) -> None:
    years = years or [2024]
    scenarios = {
        "A Europa hilft (9 GW)": Params(import_cap_gw=9.0),
        "B Europa knapp (2 GW)": Params(import_cap_gw=2.0),
        "C Autarkie (0 GW)": Params(import_cap_gw=0.0),
        "D Kein H2": Params(import_cap_gw=9.0, h2_twh=0.0),
        "E PV 31 / Wind 24": Params(import_cap_gw=9.0, pv_twh=31.0, wind_twh=24.0),
        "H 15 GW Import": Params(import_cap_gw=15.0),
        "I 3 TWh H2": Params(import_cap_gw=9.0, h2_twh=3.0),
        "J 15 GW + 3 TWh H2": Params(import_cap_gw=15.0, h2_twh=3.0),
        "K Stress 14 d, 9 GW + 3 TWh": Params(import_cap_gw=9.0, h2_twh=3.0),
        "A2 9 GW + DR": Params(import_cap_gw=9.0, dr_gw=float(H["dr_gw"]),
                                dr_gwh=float(H["dr_gwh"])),
        "L 9 GW + 3 TWh H2 + DR": Params(import_cap_gw=9.0, h2_twh=3.0,
                                          dr_gw=float(H["dr_gw"]),
                                          dr_gwh=float(H["dr_gwh"])),
        "N 9 GW + DR 100 GWh": Params(import_cap_gw=9.0,
                                       dr_gw=float(H["dr_gw"]), dr_gwh=100.0),
        "B2 2 GW + DR": Params(import_cap_gw=2.0, dr_gw=float(H["dr_gw"]),
                                dr_gwh=float(H["dr_gwh"])),
        "R 9 GW + 6 GW Reserve": Params(import_cap_gw=9.0,
                                         reserve_gw=float(H["reserve_gw"]),
                                         h2_twh=3.0),
        "S 12 GW + 6 GW Reserve": Params(import_cap_gw=12.0,
                                          reserve_gw=float(H["reserve_gw"]),
                                          h2_twh=3.0),
    }
    # Stress-Szenarien werden pro Wetterjahr gesetzt (Jänner 10.–24.).
    scenarios.update({
        "F Stress 14 d (2 GW)": Params(import_cap_gw=2.0),
        "G Stress 14 d (9 GW)": Params(import_cap_gw=9.0),
        "M Stress 2 GW + DR": Params(import_cap_gw=2.0,
            dr_gw=float(H["dr_gw"]), dr_gwh=float(H["dr_gwh"])),
        "O Stress 2 GW + DR 100": Params(import_cap_gw=2.0,
            dr_gw=float(H["dr_gw"]), dr_gwh=100.0),
    })

    all_rows: list[dict] = []
    single_results: dict[str, pd.DataFrame] = {}
    for year in years:
        weather = fetch_weather(year)
        p = build_profiles(weather)
        demand = build_demand(p)
        print(f"{year}: {len(p)} h, Last {demand.sum()/1000:.1f} TWh, "
              f"max {demand.max():.1f} GW")

        stress = p.copy()
        mask = ((stress["time"] >= f"{year}-01-10")
                & (stress["time"] < f"{year}-01-24"))
        stress.loc[mask, "wind_cf"] *= 0.10
        stress.loc[mask, "pv_cf"] *= 0.10
        demand_stress = demand.copy()
        demand_stress[mask] *= 1.15

        for name, prm in scenarios.items():
            if name.startswith(("F ", "G ", "K ", "M ", "O ")):
                d = dispatch(stress, demand_stress, prm)
            else:
                d = dispatch(p, demand, prm)
            m = metrics(d)
            m["Jahr"] = year
            m["Szenario"] = name
            all_rows.append(m)
            if len(years) == 1:
                single_results[name] = d
                print(f"  {name:26s} Lastabwurf {m['Lastabwurf (TWh)']:5.2f} TWh | "
                      f"LOLE {m['Stunden mit Lastabwurf']:4d} h")

    df_all = pd.DataFrame(all_rows)
    if len(years) == 1:
        df = df_all.drop(columns=["Jahr"]).set_index("Szenario")
        df.round(2).to_csv(HERE / "stunden_ergebnisse.csv")
        single_results["A Europa hilft (9 GW)"].to_csv(
            HERE / "stunden_detail_A.csv", index=False)
        lines = ["# Stündliche Dunkelflaute-Simulation", "",
                 "Wetter: Open-Meteo/ERA5 2024, 9 Standorte. Last/Wasser: synthetisch,",
                 "auf Jahreswerte kalibriert. Dispatch: siehe `stundensimulation.py`.", "",
                 "| Kennzahl | " + " | ".join(df.index) + " |",
                 "|---|" + "---:|" * len(df)]
        for col in df.columns:
            lines.append(f"| {col} | " + " | ".join(f"{v:.1f}" for v in df[col]) + " |")
        (HERE / "stunden_ergebnisse.md").write_text("\n".join(lines) + "\n")
        make_charts(single_results)
        print("\nGeschrieben:", HERE / "stunden_ergebnisse.csv")
        return

    df_all.round(2).to_csv(HERE / "adaequanz_30a.csv", index=False)
    g = df_all.groupby("Szenario", sort=False)
    summary = pd.DataFrame({
        "EENS_mittel_TWh": g["Lastabwurf (TWh)"].mean(),
        "EENS_median_TWh": g["Lastabwurf (TWh)"].median(),
        "EENS_p95_TWh": g["Lastabwurf (TWh)"].quantile(0.95),
        "EENS_max_TWh": g["Lastabwurf (TWh)"].max(),
        "LOLE_mittel_h": g["Stunden mit Lastabwurf"].mean(),
        "LOLE_p95_h": g["Stunden mit Lastabwurf"].quantile(0.95),
        "LOLE_max_h": g["Stunden mit Lastabwurf"].max(),
        "Import_mittel_TWh": g["Importe (TWh)"].mean(),
        "Netto_mittel_TWh": g["Nettoimport (TWh)"].mean(),
        "Reserve_mittel_TWh": g["Reserve (TWh)"].mean(),
    })
    worst = df_all.loc[df_all.groupby("Szenario")["Lastabwurf (TWh)"].idxmax(),
                       ["Szenario", "Jahr"]].set_index("Szenario")["Jahr"]
    summary["Worst_Year"] = worst
    summary = summary.reindex(list(scenarios))
    summary.round(2).to_csv(HERE / "adaequanz_summary.csv")
    lines = ["# Mehrjahres-Adäquanz (ERA5)", "",
             f"Jahre: {years[0]}–{years[-1]} ({len(years)} Jahre). "
             "Wetter: Open-Meteo/ERA5, 9 Standorte, stündlich.", "",
             "| Szenario | EENS mean | EENS p95 | EENS max | LOLE mean | LOLE max | Worst Year |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for name, r in summary.iterrows():
        lines.append(f"| {name} | {r.EENS_mittel_TWh:.2f} | {r.EENS_p95_TWh:.2f} | "
                     f"{r.EENS_max_TWh:.2f} | {r.LOLE_mittel_h:.0f} | "
                     f"{r.LOLE_max_h:.0f} | {int(r.Worst_Year)} |")
    (HERE / "adaequanz_30a.md").write_text("\n".join(lines) + "\n")
    print("\nGeschrieben:", HERE / "adaequanz_30a.csv",
          HERE / "adaequanz_summary.csv")
    print(summary.round(1).to_string())




def make_charts(results: dict[str, pd.DataFrame]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.edgecolor": "#888888", "axes.labelcolor": "#333333",
        "text.color": "#222222", "xtick.color": "#444444", "ytick.color": "#444444",
        "figure.facecolor": "white", "axes.facecolor": "white",
    })
    d = results["A Europa hilft (9 GW)"]
    # schlimmstes 14-Tage-Fenster (Residuallast vor Flexibilität)
    s_res = pd.Series(np.maximum(d["residual"], 0).to_numpy())
    i = int(s_res.rolling(14 * 24).sum().idxmax())
    w = d.iloc[max(0, i - 14 * 24 + 1):i + 1]
    fig, ax = plt.subplots(figsize=(11, 4.6))
    layers = [w["wind"], w["pv"], w["hydro_ror"], w["bio"], w["hydro"],
              w["battery"], w["h2"], w["dr"], w["import"]]
    labels = ["Wind", "PV", "Laufwasser", "Biomasse/Abfall/Gas", "Hydro",
              "Batterie", "H₂", "DR", "Import"]
    colors = ["#2f6f9f", "#c9a227", "#7fb3c8", "#5c8a3c", "#1b4f72",
              "#4f9d8a", "#a34d6f", "#b07aa1", "#c0504d"]
    ax.stackplot(w["time"], *layers, labels=labels, colors=colors, alpha=0.92)
    supply = sum(layers)
    ax.fill_between(w["time"], supply, w["demand"], where=w["demand"] > supply,
                    color="#8b0000", alpha=0.55, label="Lastabwurf")
    ax.plot(w["time"], w["demand"], color="#111111", lw=1.8, label="Last")
    ax.set_ylim(0, 26)
    ax.set_ylabel("GW")
    ax.set_title(f"Schlimmste 14 Tage: {w['time'].iloc[0]:%d.%m.}–{w['time'].iloc[-1]:%d.%m.%Y} "
                 f"(Szenario A, 9 GW Import)", loc="left", fontsize=11)
    ax.legend(ncol=3, frameon=False, fontsize=7, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "stunden_winter.png", dpi=170)
    fig.savefig(FIG / "stunden_winter.svg")
    plt.close(fig)

    # Speicher über das Jahr
    fig, ax = plt.subplots(figsize=(11, 3.8))
    ax.plot(d["time"], d["soc_hydro"] / 1000, color="#7fb3c8", lw=1.2, label="Hydro (TWh)")
    ax.plot(d["time"], d["soc_battery"] / 1000, color="#2f6f9f", lw=1.2, label="Batterie (TWh)")
    ax.plot(d["time"], d["soc_h2"] / 1000, color="#5c8a3c", lw=1.2, label="H₂ (TWh)")
    ax.set_ylabel("Speicher (TWh)")
    ax.set_title("Speicherstände 2024: Hydro saisonal, Batterie täglich, H₂ als Reserve",
                 loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=9, ncol=3)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "stunden_speicher.png", dpi=170)
    fig.savefig(FIG / "stunden_speicher.svg")
    plt.close(fig)

    # Dauerlinie der Residuallast
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    for name, dd in results.items():
        s = np.sort(np.maximum(dd["residual"], 0).to_numpy())[::-1]
        ax.plot(np.arange(len(s)) / len(s) * 100, s, lw=1.4, label=name)
    ax.set_xlabel("Stunden im Jahr (%)")
    ax.set_ylabel("Residuallast (GW)")
    ax.set_title("Dauerlinie: Wie oft ist das System auf Import/Speicher angewiesen?",
                 loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "stunden_dauerlinie.png", dpi=170)
    fig.savefig(FIG / "stunden_dauerlinie.svg")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--jahre", default="2024",
                        help="2024, 1995-2024 oder 1995,2000,2024")
    args = parser.parse_args()
    main(parse_years(args.jahre))
