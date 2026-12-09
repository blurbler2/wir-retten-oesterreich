"""Minimaltests für die flexible Elektrolyse und den Reserve-Standard."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "03_Modell"))

import stundensimulation as sim  # noqa: E402


def _run(import_gw: float, reserve_gw: float, h2_twh: float):
    weather = sim.fetch_weather()
    profiles = sim.build_profiles(weather)
    demand = sim.build_demand(profiles)
    params = sim.Params(import_cap_gw=import_gw, reserve_gw=reserve_gw,
                        h2_twh=h2_twh)
    return sim.dispatch(profiles, demand, params)


def test_cop_temperatur() -> None:
    assert float(np.asarray(sim.wp_cop(-20.0))) == 1.0
    assert float(np.asarray(sim.wp_cop(0.0))) > 3.0
    assert float(np.asarray(sim.wp_cop(10.0))) <= float(sim.H["cop_max"])


def test_hydro_factor() -> None:
    w = sim.fetch_weather(2024)
    p = sim.build_profiles(w)
    d = sim.build_demand(p)
    base = sim.dispatch(p, d, sim.Params(import_cap_gw=12.0, reserve_gw=6.0,
                                         h2_twh=3.0))
    dry = sim.dispatch(p, d, sim.Params(import_cap_gw=12.0, reserve_gw=6.0,
                                        h2_twh=3.0, hydro_factor=0.9))
    # Weniger Zufluss muss die must-run-Erzeugung um ~4,8 TWh senken.
    assert (base["must"].sum() - dry["must"].sum()) / 1000 > 3.0
    assert dry["unmet"].sum() >= base["unmet"].sum()


def test_wetter_cache() -> None:
    assert len(sim.fetch_weather(2024)) == 8784
    assert len(sim.fetch_weather(1995)) == 8760


def test_jahresliste() -> None:
    years = sim.parse_years("1995-2024")
    assert len(years) == 30
    assert years[0] == 1995 and years[-1] == 2024
    assert sim.parse_years("2024") == [2024]


def test_energieerhaltung() -> None:
    """Erzeugung + Import + Lastabwurf ≈ Last + Export + Abregelung + Laden."""
    d = _run(9.0, 0.0, 1.5)
    supply = (d["must"] + d["hydro"] + d["battery"] + d["h2"] + d["dr"]
              + d["import"] + d["reserve"] + d["unmet"]).sum()
    sink = (d["demand"] + d["ely"] + d["export"] + d["curtail"]
            + d["hydro_charge"] + d["battery_charge"] + d["dr_charge"]).sum()
    assert abs(supply - sink) / sink < 0.02, f"Bilanz: {supply:.1f} vs {sink:.1f}"


def test_elektrolyse_jahresziel() -> None:
    d = _run(9.0, 0.0, 1.5)
    ely = d["ely"].sum() / 1000
    assert abs(ely - 13.8) <= 0.15, f"Elektrolyse: {ely:.2f} TWh"
    assert abs((d["demand"].sum() + d["ely"].sum()) / 1000 - 131.2) <= 0.1


def test_basis_erfuellt_standard() -> None:
    d = _run(12.0, 6.0, 3.0)
    unmet = d["unmet"].sum() / 1000
    hours = int((d["unmet"] > 1e-6).sum())
    assert unmet <= 0.01, f"Lastabwurf: {unmet:.3f} TWh"
    assert hours <= 3, f"LOLE: {hours} h"
