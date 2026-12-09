#!/usr/bin/env python3
"""
Wir retten Österreich — transparentes Mengen-, Leistungs- und Kostenmodell
=========================================================================

Zweck
-----
Vergleich zweier Transformationspfade für Österreich 2050:

  G1  "Nationaler Ansatz"      maximale heimische Aufbringung, minimale Importe
  G2  "Europa und die Welt"    arbeitsteilige Einbindung, Importe von Molekülen

Das Modell ist bewusst klein und nachrechenbar. Es erhebt keinen Anspruch auf
Optimierung; es prüft die *Physik* der Vorschläge (Jahresbilanz, Winterbilanz,
Leistung, Speicher) und ordnet Kosten und Emissionen größenordnungsmäßig ein.

Datenbasis 2025 (Quelle: BMWET, "Energie in Österreich 2026", Energiebilanz
Statistik Austria; Werte auf TWh gerundet):

  Energetischer Endverbrauch          292,81 TWh   (1.054,1 PJ)
  davon Strom                          63,9  TWh
  Bruttostromerzeugung 2024            78,8  TWh
  Stromverbrauch 2024 (brutto)         72,0  TWh
  Importabhängigkeit (Bruttoinlands-
  verbrauch)                           64   %
  Energieimporte 2025                  12,7 Mrd. EUR, Saldo -7,8 Mrd. EUR

Alle 2050-Werte sind Szenario-Annahmen, keine Prognosen. Die Annahmen stehen
in 03_Modell/annahmen.md und als Konstanten im Kopf dieses Skripts.

Aufruf:  python3 modell.py
Erzeugt: ergebnisse.csv, ergebnisse.json, ergebnisse.md, abbildungen/*.svg
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FIG = HERE / "abbildungen"
FIG.mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Basisdaten 2025
# ---------------------------------------------------------------------------

E_2025_TWH = 292.81          # energetischer Endverbrauch, inkl. Umgebungswärme
E_2025_PJ = 1054.1
TWH_PER_PJ = 1 / 3.6

# Struktur des energetischen Endverbrauchs 2025, in Prozent
CARRIER_SHARE_2025 = {
    "Öl": 33.2,
    "Gas": 17.3,
    "Kohle": 1.0,
    "Strom": 21.8,
    "Fernwärme": 7.0,
    "Biomasse": 15.3,
    "Brennbare Abfälle": 1.4,
    "Umgebungswärme": 3.3,
}

# Sektoren 2025, in PJ (Energiebilanz)
SECTOR_PJ_2025 = {
    "Industrie": 284.0,
    "Verkehr": 335.8,
    "Haushalte": 309.7,
    "Dienstleistungen": 99.6,
    "Landwirtschaft": 25.1,
}

# Bruttostromerzeugung 2024 nach Energieträgern, in PJ (Energie in Österreich 2026)
GEN_2024_PJ = {
    "Laufkraft": 119.7,
    "Speicherkraft": 44.8,
    "Wind": 33.3,
    "PV": 29.3,
    "Biogen": 16.8,
    "Erdgas": 27.1,
    "Öl": 2.6,
    "Kohlegase": 7.0,
    "Brennbare Abfälle": 2.7,
    "Kohle": 0.1,
}
# Erneuerbarer Strom 2024 (RED II, in GWh) — netto ohne Pumpspeicherung
RENEWABLE_EL_2024_GWH = {
    "Wasserkraft": 43545,
    "Wind": 8530,
    "PV": 8143,
    "Feste biogene Energien": 3615,
    "Sonstige biogene Energien": 994,
}
EL_CONSUMPTION_2024_TWH = 72.0

# Emissionsfaktoren, t CO2 / MWh (Verbrennung, ohne Vorkette)
EF = {"Öl": 0.26, "Gas": 0.20, "Kohle": 0.34, "Brennbare Abfälle": 0.20}

# ---------------------------------------------------------------------------
# 2. Kalibrierung der 2025-Matrix (Sektor x Energieträger)
# ---------------------------------------------------------------------------

# Startschätzung aus der Energiebilanz; Zeilen- und Spaltensummen werden per
# iterativem Proportionalfitting (RAS) exakt auf die offiziellen Randsummen
# gezogen. Die Startwerte beeinflussen nur die Aufteilung, nicht die Summen.
SEED_2025 = pd.DataFrame(
    [
        # Öl,   Gas,  Kohle, Strom, FW,  Biom., Abfall, Umgeb.
        [6.0, 27.0, 2.9, 22.0, 2.0, 15.0, 4.1, 0.0],   # Industrie
        [84.5, 1.3, 0.0, 3.2, 0.0, 4.2, 0.0, 0.0],     # Verkehr
        [4.0, 18.0, 0.0, 18.5, 8.5, 27.0, 0.0, 9.7],   # Haushalte
        [2.2, 4.4, 0.0, 14.5, 9.8, 2.5, 0.0, 0.0],     # Dienstleistungen
        [4.5, 0.7, 0.0, 5.0, 0.5, 0.7, 0.0, 0.0],      # Landwirtschaft
    ],
    index=list(SECTOR_PJ_2025),
    columns=list(CARRIER_SHARE_2025),
)


def ras(matrix: pd.DataFrame, row_targets: pd.Series, col_targets: pd.Series,
        iterations: int = 500) -> pd.DataFrame:
    """Iteratives Proportionalfitting: trifft Zeilen- und Spaltensummen exakt."""
    m = matrix.astype(float).copy()
    for _ in range(iterations):
        m *= (row_targets / m.sum(axis=1)).to_numpy()[:, None]
        m *= (col_targets / m.sum(axis=0)).to_numpy()[None, :]
    assert np.allclose(m.sum(axis=1), row_targets, atol=1e-6)
    assert np.allclose(m.sum(axis=0), col_targets, atol=1e-6)
    return m


col_2025 = pd.Series({k: E_2025_TWH * v / sum(CARRIER_SHARE_2025.values())
                      for k, v in CARRIER_SHARE_2025.items()})
row_2025 = pd.Series({k: E_2025_TWH * v / sum(SECTOR_PJ_2025.values())
                      for k, v in SECTOR_PJ_2025.items()})
END_2025 = ras(SEED_2025, row_2025, col_2025)

# ---------------------------------------------------------------------------
# 3. Szenarien 2050
# ---------------------------------------------------------------------------

@dataclass
class Scenario:
    name: str
    short: str
    final: dict[str, dict[str, float]]        # Sektor -> Träger -> TWh
    ambient_heat: float                        # Umgebungswärme (unentgeltlich)
    generation: dict[str, float]               # Träger -> TWh (brutto)
    h2_demand: float                           # gesamter H2-Bedarf, TWh
    h2_domestic: float                         # davon im Inland erzeugt, TWh
    el_import: float                           # geplanter Stromimportsaldo, TWh
    battery_gwh: float
    battery_gw: float
    renovation_bn: float                       # Sanierungsinvestition bis 2050
    heatpump_bn: float                         # Mehrkosten WP vs. Kessel
    grid_bn: float                             # Netzausbau bis 2050
    other_bn: float                            # Speicher, Elektrolyse, etc.
    ccs_mt: float = 0.0
    note: str = ""

    @property
    def final_total(self) -> float:
        return sum(sum(v.values()) for v in self.final.values())

    @property
    def direct_el(self) -> float:
        return sum(v.get("Strom", 0.0) for v in self.final.values())

    @property
    def h2_import(self) -> float:
        return max(0.0, self.h2_demand - self.h2_domestic)


G1 = Scenario(
    name="Gruppe 1 — Der nationale Ansatz",
    short="G1",
    final={
        "Industrie": {"Strom": 34.0, "H2": 7.0, "Biomasse": 9.0,
                      "Gas": 3.0, "Brennbare Abfälle": 1.0, "Fernwärme": 1.0},
        "Verkehr": {"Strom": 30.0, "H2": 4.0, "E-Fuels": 3.0, "Biomasse": 1.0},
        "Haushalte": {"Strom": 28.0, "Fernwärme": 7.0, "Biomasse": 4.0, "Gas": 1.0},
        "Dienstleistungen": {"Strom": 13.5, "Fernwärme": 3.5, "Biomasse": 1.0},
        "Landwirtschaft": {"Strom": 5.0, "Öl": 1.5},
    },
    ambient_heat=22.0,
    generation={"Wasserkraft": 48.0, "Wind": 28.0, "PV": 38.0,
                "Biomasse": 5.0, "Abfälle": 1.0, "Gas-CHP": 1.0},
    h2_demand=11.0,
    h2_domestic=9.0,
    el_import=14.0,
    battery_gwh=40.0,
    battery_gw=10.0,
    renovation_bn=55.0,
    heatpump_bn=14.0,
    grid_bn=16.0,
    other_bn=8.0,
    ccs_mt=0.0,
    note="Maximale heimische Wertschöpfung; Restimporte nur als Winterreserve.",
)

G2 = Scenario(
    name="Gruppe 2 — Europa und die Welt",
    short="G2",
    final={
        "Industrie": {"Strom": 30.0, "H2": 14.0, "Biomasse": 8.0,
                      "Gas": 5.0, "Brennbare Abfälle": 2.0, "Fernwärme": 1.0},
        "Verkehr": {"Strom": 28.0, "H2": 4.0, "E-Fuels": 5.0,
                    "Biomasse": 1.0, "Gas": 2.0},
        "Haushalte": {"Strom": 27.0, "Fernwärme": 8.0, "Biomasse": 5.0, "Gas": 2.0},
        "Dienstleistungen": {"Strom": 13.0, "Fernwärme": 4.0,
                             "Biomasse": 1.0, "Gas": 1.0},
        "Landwirtschaft": {"Strom": 4.5, "Öl": 2.0},
    },
    ambient_heat=20.0,
    generation={"Wasserkraft": 48.0, "Wind": 24.0, "PV": 32.0,
                "Biomasse": 5.0, "Abfälle": 1.0, "H2-CHP": 3.0},
    h2_demand=20.0,
    h2_domestic=11.0,
    el_import=12.0,
    battery_gwh=30.0,
    battery_gw=8.0,
    renovation_bn=45.0,
    heatpump_bn=12.0,
    grid_bn=12.0,
    other_bn=9.0,
    ccs_mt=1.5,
    note="Arbeitsteilung: Strom aus der Region, Moleküle aus Europa/Welt.",
)

SCENARIOS = [G1, G2]

# ---------------------------------------------------------------------------
# 4. Jahresbilanz Strom
# ---------------------------------------------------------------------------

EL_LOSS = 0.055              # Netzverluste + Pumpspeicherverluste
ELECTROLYSIS_EFF = 0.65      # TWh H2 je TWh Strom
H2_CCGT_EFF = 0.55


def annual_balance(s: Scenario) -> dict[str, float]:
    el_for_h2 = s.h2_domestic / ELECTROLYSIS_EFF
    demand = (s.direct_el + el_for_h2) * (1 + EL_LOSS)
    gen = sum(s.generation.values())
    # H2-CHP verbraucht H2, ist aber schon in generation enthalten:
    # der Brennstoffbedarf wird dem H2-Bedarf zugerechnet.
    net_import = demand - gen
    return {
        "Stromnachfrage (brutto)": demand,
        "Stromerzeugung (brutto)": gen,
        "Nettoimport Strom": net_import,
        "Elektrolyse-Strom": el_for_h2,
        "Direktstrom Endverbrauch": s.direct_el,
    }


# ---------------------------------------------------------------------------
# 5. Monatsbilanz (Saisonalität)
# ---------------------------------------------------------------------------

MONTHS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]

# Normierte Monatsprofile (Summe = 12). Annahmen, keine Messreihen:
DEMAND_PROFILE = np.array([1.28, 1.20, 1.08, 0.94, 0.84, 0.78,
                           0.78, 0.78, 0.84, 0.94, 1.08, 1.26])
HYDRO_ROR_PROFILE = np.array([0.72, 0.72, 0.82, 1.00, 1.20, 1.35,
                              1.32, 1.18, 1.02, 0.88, 0.78, 0.72])
WIND_PROFILE = np.array([1.38, 1.32, 1.20, 1.00, 0.84, 0.68,
                         0.62, 0.68, 0.86, 1.02, 1.18, 1.32])
PV_PROFILE = np.array([0.30, 0.52, 0.92, 1.28, 1.56, 1.62,
                       1.60, 1.44, 1.12, 0.78, 0.42, 0.28])


def normalized(a: np.ndarray) -> np.ndarray:
    return a / a.sum() * 12.0


def monthly_balance(s: Scenario) -> pd.DataFrame:
    bal = annual_balance(s)
    demand = normalized(DEMAND_PROFILE) / 12 * bal["Stromnachfrage (brutto)"]
    gen = s.generation
    hydro_ror = 0.70 * gen["Wasserkraft"]
    hydro_storage = 0.30 * gen["Wasserkraft"]
    must_run = (
        normalized(HYDRO_ROR_PROFILE) / 12 * hydro_ror
        + normalized(WIND_PROFILE) / 12 * gen["Wind"]
        + normalized(PV_PROFILE) / 12 * gen["PV"]
        + np.full(12, gen["Biomasse"] / 12)
        + np.full(12, gen["Abfälle"] / 12)
    )
    h2_chp = gen.get("H2-CHP", 0.0)
    gas_chp = gen.get("Gas-CHP", 0.0)
    must_run = must_run + np.full(12, (h2_chp + gas_chp) / 12)

    # Speicherhydro: 30 % der Wasserkraft. Das Energieangebot ist der natürliche
    # Zufluss (Monatsprofil), nicht "überschüssiger" Strom. Der Speicher verschiebt
    # Zufluss zwischen Monaten (cap = 3 TWh nutzbarer Speicher, max. 5 TWh/Monat).
    inflow = normalized(HYDRO_ROR_PROFILE) / 12 * hydro_storage
    cap = 3.0  # nutzbarer Jahresspeicher (TWh); konservativ, nicht die Jahresenergie
    max_rate = 5.0
    soc = 0.0
    for _year in range(12):
        residual = demand - must_run - inflow
        discharge = np.zeros(12)
        for i in range(12):
            if residual[i] > 0:
                d = min(residual[i], soc, max_rate)
                discharge[i] = d
                soc -= d
                residual[i] -= d
            else:
                c = min(-residual[i], max_rate, cap - soc)
                soc += c
                residual[i] += c
    return pd.DataFrame({
        "Monat": MONTHS,
        "Nachfrage": demand,
        "Dargebot": must_run + inflow,
        "Residuallast": demand - must_run - inflow,
        "Speicherhydro": discharge,
        "Restdefizit": np.maximum(residual, 0),
        "Überschuss": np.maximum(-residual, 0),
    })


# ---------------------------------------------------------------------------
# 6. Kosten
# ---------------------------------------------------------------------------

WACC = 0.05


def crf(n: int, r: float = WACC) -> float:
    return r / (1 - (1 + r) ** -n)


COST = {
    # CAPEX in EUR/kW bzw. EUR/kWh, Vollaststunden, Laufzeit
    "PV":        dict(capex=700_000, hours=1050, life=30, om=0.015),
    "Wind":      dict(capex=1_500_000, hours=2300, life=25, om=0.020),
    "Wasserkraft": dict(capex=3_000_000, hours=3400, life=50, om=0.010),
    "Biomasse":  dict(capex=2_500_000, hours=5000, life=25, om=0.030),
    "Batterie":  dict(capex=320, hours=None, life=15, om=0.010),   # EUR/kWh
    "Elektrolyse": dict(capex=900_000, hours=3500, life=20, om=0.020),
}
PRICE = {                      # EUR/MWh, 2050, real
    "Stromimport": 90.0,
    "H2-Import": 120.0,
    "E-Fuels": 220.0,
    "Gas": 45.0,
    "Öl": 90.0,
    "CO2": 150.0,              # EUR/t
}
BASE_GEN = {                   # heimische Erzeugung 2024 in TWh (netto, gerundet)
    "Wasserkraft": 43.5,
    "Wind": 8.5,
    "PV": 8.1,
    "Biomasse": 4.6,
}


def annual_cost(s: Scenario) -> pd.DataFrame:
    rows = []
    for tech, target in s.generation.items():
        if tech not in COST or tech not in BASE_GEN:
            continue
        add = max(0.0, target - BASE_GEN[tech])
        if add <= 0:
            continue
        c = COST[tech]
        kw = add * 1e6 / c["hours"]                     # kWh / h -> kW
        capex = kw * c["capex"]
        annual = capex * crf(c["life"]) + capex * c["om"]
        rows.append({"Posten": f"{tech} (Zubau {add:.1f} TWh)",
                     "Investition Mrd. EUR": capex / 1e9,
                     "Jahreskosten Mrd. EUR/a": annual / 1e9})
    # Batterien
    cap = s.battery_gwh * 1e6 * COST["Batterie"]["capex"] / 1e9
    rows.append({"Posten": f"Batterien ({s.battery_gwh:.0f} GWh)",
                 "Investition Mrd. EUR": cap,
                 "Jahreskosten Mrd. EUR/a":
                     cap * (crf(COST["Batterie"]["life"]) + COST["Batterie"]["om"])})
    # Elektrolyse
    if s.h2_domestic > 0:
        kw = (s.h2_domestic / ELECTROLYSIS_EFF) * 1e6 / COST["Elektrolyse"]["hours"]
        capex = kw * COST["Elektrolyse"]["capex"] / 1e9
        rows.append({"Posten": f"Elektrolyse ({s.h2_domestic:.0f} TWh H2)",
                     "Investition Mrd. EUR": capex,
                     "Jahreskosten Mrd. EUR/a":
                         capex * (crf(COST["Elektrolyse"]["life"]) + 0.02)})
    # Netze, Sanierung, Wärmepumpen (Sammelposten, 25 Jahre)
    for label, bn in [("Netzausbau", s.grid_bn),
                      ("Gebäudesanierung", s.renovation_bn),
                      ("Wärmepumpen (Mehrkosten)", s.heatpump_bn),
                      ("Sonstiges (Speicher, H2, Digitalisierung)", s.other_bn)]:
        rows.append({"Posten": label, "Investition Mrd. EUR": bn,
                     "Jahreskosten Mrd. EUR/a": bn * crf(25)})
    # Importe: wirtschaftlich zählt der Winterbezug, nicht der Jahressaldo.
    bal = annual_balance(s)
    mb = monthly_balance(s)
    winter_gap = mb["Restdefizit"].sum()
    summer_surplus = mb["Überschuss"].sum()
    imports = []
    imports.append(("Stromimport Winter", winter_gap * PRICE["Stromimport"] / 1000))
    imports.append(("Stromexport Sommer", -summer_surplus * 0.6 * PRICE["Stromimport"] / 1000))
    if s.h2_import > 0:
        imports.append(("H2-Import", s.h2_import * PRICE["H2-Import"] / 1000))
    ef = s.final["Verkehr"].get("E-Fuels", 0.0)
    if ef > 0:
        imports.append(("E-Fuels", ef * PRICE["E-Fuels"] / 1000))
    for sec, carriers in s.final.items():
        for carrier, amount in carriers.items():
            if carrier in ("Gas", "Öl"):
                imports.append((f"{carrier} ({sec})", amount * PRICE[carrier] / 1000))
    imp = sum(v for _, v in imports)
    rows.append({"Posten": "Importe (Betrieb)", "Investition Mrd. EUR": 0.0,
                 "Jahreskosten Mrd. EUR/a": imp})
    df = pd.DataFrame(rows)
    return df


def emissions(s: Scenario) -> dict[str, float]:
    """CO2 aus verbleibender Verbrennung + Prozess-/Nicht-CO2-Rest."""
    co2 = 0.0
    for sec, carriers in s.final.items():
        for carrier, amount in carriers.items():
            co2 += amount * EF.get(carrier, 0.0)
    # H2-CHP: H2 ist klimaneutral, Gas-CHP zählt über Gas
    process = 3.0          # Zement, Kalk, Chemie (nicht vermeidbar)
    agri = 4.5             # CH4/N2O Landwirtschaft
    waste = 0.7            # Deponie/Rest
    rest = process + agri + waste - s.ccs_mt
    return {"Verbrennung": co2, "Restemissionen": rest, "Brutto": co2 + rest}


# ---------------------------------------------------------------------------
# 7. Auswertung
# ---------------------------------------------------------------------------

def sensitivity(s: Scenario, demand_factor: float = 1.0,
                yield_factor: float = 1.0,
                h2_import_max: float | None = None) -> dict[str, float]:
    """Einfache Bandbreiten: Nachfrage, Erntejahr, Importverfügbarkeit."""
    import copy
    t = copy.deepcopy(s)
    for sec in t.final:
        for c in t.final[sec]:
            t.final[sec][c] *= demand_factor
    t.h2_demand *= demand_factor
    t.h2_domestic *= demand_factor
    for g in t.generation:
        if g in ("Wind", "PV", "Wasserkraft"):
            t.generation[g] *= yield_factor
    if h2_import_max is not None:
        t.h2_domestic = max(t.h2_domestic, t.h2_demand - h2_import_max)
    bal = annual_balance(t)
    mb = monthly_balance(t)
    # Kapitalkosten bleiben auf Basisausbau; nur Importkosten ändern sich.
    base_cost = annual_cost(s)["Jahreskosten Mrd. EUR/a"].sum()
    base_mb = monthly_balance(s)
    delta = ((mb["Restdefizit"].sum() - base_mb["Restdefizit"].sum())
             - 0.6 * (mb["Überschuss"].sum() - base_mb["Überschuss"].sum())) \
            * PRICE["Stromimport"] / 1000
    return {
        "Winterlücke (TWh)": mb["Restdefizit"].sum(),
        "Stromimport (TWh)": bal["Nettoimport Strom"],
        "Jahreskosten (Mrd. EUR/a)": base_cost + delta,
        "H2-Import (TWh)": t.h2_import,
    }


def summary(s: Scenario) -> dict[str, float]:
    bal = annual_balance(s)
    em = emissions(s)
    cost = annual_cost(s)
    mb = monthly_balance(s)
    return {
        "Endenergie inkl. Umgebungswärme (TWh)": s.final_total,
        "Endenergie bezahlt (TWh)": s.final_total - s.ambient_heat,
        "Reduktion vs. 2025 (%)": 100 * (1 - (s.final_total - s.ambient_heat)
                                         / (E_2025_TWH - 9.66)),
        "Direktstrom (TWh)": s.direct_el,
        "Stromnachfrage brutto (TWh)": bal["Stromnachfrage (brutto)"],
        "Heimische Erzeugung (TWh)": bal["Stromerzeugung (brutto)"],
        "Nettoimport Strom (TWh)": bal["Nettoimport Strom"],
        "Importquote Strom (%)": 100 * bal["Nettoimport Strom"] / bal["Stromnachfrage (brutto)"],
        "H2-Bedarf (TWh)": s.h2_demand,
        "H2-Import (TWh)": s.h2_import,
        "Winterlücke (TWh)": mb["Restdefizit"].sum(),
        "Sommerüberschuss (TWh)": mb["Überschuss"].sum(),
        "Max. Monatsdefizit (TWh)": mb["Restdefizit"].max(),
        "Max. Defizitleistung (GW)": mb["Restdefizit"].max() / 730 * 1000,
        "Investitionen (Mrd. EUR)": cost["Investition Mrd. EUR"].sum(),
        "Jahreskosten (Mrd. EUR/a)": cost["Jahreskosten Mrd. EUR/a"].sum(),
        "Importquote Endenergie (%)": 100 * (
            sum(v.get("Öl", 0) + v.get("Gas", 0) for v in s.final.values())
            + s.h2_import + s.final["Verkehr"].get("E-Fuels", 0)
            + max(0.0, bal["Nettoimport Strom"])) / s.final_total,
        "Spitzenlast (GW, Schätzung)": bal["Stromnachfrage (brutto)"] / 8760 * 1.6 * 1000,
        "Investition je Kopf (EUR/a)": cost["Investition Mrd. EUR"].sum() * 1e9 / 9.1e6 / 25,
        "CO2 Verbrennung (Mt)": em["Verbrennung"],
        "Restemissionen (Mt)": em["Restemissionen"],
        "CO2 brutto (Mt)": em["Brutto"],
    }


def main() -> None:
    print("2025 Endenergie (TWh), kalibriert:")
    print(END_2025.round(1).to_string())
    print("\nSummen:", END_2025.sum().round(1).to_dict())

    out = {}
    for s in SCENARIOS:
        out[s.short] = summary(s)
        print(f"\n=== {s.name}")
        for k, v in out[s.short].items():
            print(f"  {k:35s} {v:8.1f}")

    # CSV: langformat
    rows = []
    for s in SCENARIOS:
        for k, v in summary(s).items():
            rows.append({"Szenario": s.short, "Kennzahl": k, "Wert": round(v, 2)})
    pd.DataFrame(rows).to_csv(HERE / "ergebnisse.csv", index=False)

    # Monatsbilanzen
    for s in SCENARIOS:
        mb = monthly_balance(s)
        mb.round(2).to_csv(HERE / f"monatsbilanz_{s.short}.csv", index=False)

    # Sensitivitäten
    sens_rows = []
    for s in SCENARIOS:
        cases = [
            ("Basis", {}),
            ("Nachfrage +10 %", {"demand_factor": 1.10}),
            ("Schwaches Wind-/PV-Jahr (-15 %)", {"yield_factor": 0.85}),
            ("Kein H2-Import", {"h2_import_max": 0.0}),
        ]
        for label, kw in cases:
            r = sensitivity(s, **kw)
            sens_rows.append({"Szenario": s.short, "Fall": label, **r})
    sens = pd.DataFrame(sens_rows)
    sens.to_csv(HERE / "sensitivitaet.csv", index=False)
    print("\nSensitivitäten:")
    print(sens.round(1).to_string(index=False))

    with open(HERE / "ergebnisse.json", "w") as f:
        json.dump({"kennzahlen": out,
                   "monatsbilanz": {s.short: monthly_balance(s).round(2).to_dict("records")
                                    for s in SCENARIOS},
                   "kosten": {s.short: annual_cost(s).round(3).to_dict("records")
                              for s in SCENARIOS},
                   "sensitivitaet": sens.round(2).to_dict("records")},
                  f, indent=2, ensure_ascii=False)

    make_charts(sens)
    make_markdown(out, sens)

    print("\nGeschrieben:", HERE / "ergebnisse.csv", HERE / "ergebnisse.json")


def make_charts(sens: pd.DataFrame) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.edgecolor": "#888888", "axes.labelcolor": "#333333",
        "text.color": "#222222", "xtick.color": "#444444", "ytick.color": "#444444",
        "figure.facecolor": "white", "axes.facecolor": "white",
    })
    colors = {"Öl": "#8c6d4f", "Gas": "#c9a227", "Kohle": "#4d4d4d",
              "Strom": "#2f6f9f", "Fernwärme": "#a34d6f", "Biomasse": "#5c8a3c",
              "Brennbare Abfälle": "#7f7f7f", "Umgebungswärme": "#7fb3c8",
              "H2": "#4f9d8a", "E-Fuels": "#b07aa1"}

    # 1) Endenergie 2025 vs. 2050
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    series = {}
    for c in END_2025.columns:
        series[("2025", c)] = END_2025[c].sum()
    for s in SCENARIOS:
        for sec, cars in s.final.items():
            for c, v in cars.items():
                series[(s.short, c)] = series.get((s.short, c), 0) + v
        series[(s.short, "Umgebungswärme")] = s.ambient_heat
    groups = ["2025", "G1", "G2"]
    carriers = ["Strom", "H2", "E-Fuels", "Biomasse", "Fernwärme",
                "Umgebungswärme", "Gas", "Öl", "Kohle", "Brennbare Abfälle"]
    bottom = np.zeros(len(groups))
    for c in carriers:
        vals = np.array([series.get((g, c), 0) for g in groups])
        if vals.sum() == 0:
            continue
        ax.bar(groups, vals, bottom=bottom, label=c, color=colors.get(c, "#999999"),
               width=0.55, edgecolor="none")
        bottom += vals
    for i, g in enumerate(groups):
        ax.text(i, bottom[i] + 4, f"{bottom[i]:.0f}", ha="center", fontsize=9)
    ax.set_ylabel("TWh/a")
    ax.set_title("Energetischer Endverbrauch 2025 und 2050 (inkl. Umgebungswärme)",
                 loc="left", fontsize=11)
    ax.legend(ncol=5, frameon=False, fontsize=8, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, 335)
    fig.tight_layout()
    fig.savefig(FIG / "endenergie.svg", transparent=False)
    fig.savefig(FIG / "endenergie.png", dpi=170, transparent=False)
    plt.close(fig)

    # 2) Monatsbilanz: Residuallast
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3), sharey=True)
    for ax, s in zip(axes, SCENARIOS):
        mb = monthly_balance(s)
        x = np.arange(12)
        ax.bar(x, mb["Restdefizit"], color="#c0504d", label="Importbedarf")
        ax.bar(x, -mb["Überschuss"], color="#5c8a3c", label="Überschuss")
        ax.axhline(0, color="#444444", lw=0.8)
        ax.set_xticks(x, mb["Monat"])
        ax.set_title(f"{s.short}: Winterlücke {mb['Restdefizit'].sum():.1f} TWh",
                     loc="left", fontsize=11)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#dddddd", lw=0.6)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("TWh/Monat")
    axes[0].legend(frameon=False, fontsize=8, loc="lower left")
    fig.suptitle("Monatsbilanz 2050: Der Winter ist das Problem, nicht das Jahr",
                 x=0.01, ha="left", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "monatsbilanz.svg", transparent=False)
    fig.savefig(FIG / "monatsbilanz.png", dpi=170, transparent=False)
    plt.close(fig)

    # 3) Kosten
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    width = 0.36
    for i, s in enumerate(SCENARIOS):
        cost = annual_cost(s)
        capex = cost[cost["Posten"] != "Importe (Betrieb)"]["Jahreskosten Mrd. EUR/a"].sum()
        imports = cost[cost["Posten"] == "Importe (Betrieb)"]["Jahreskosten Mrd. EUR/a"].sum()
        ax.bar(i, capex, width, color="#2f6f9f")
        ax.bar(i, imports, width, bottom=capex, color="#c9a227")
        if capex > 1.5:
            ax.text(i, capex / 2, "Kapital", color="white", ha="center",
                    va="center", fontsize=8)
        if imports > 1.0:
            ax.text(i, capex + imports / 2, "Importe", color="#3a2a00",
                    ha="center", va="center", fontsize=8)
        ax.text(i, capex + imports + 0.3, f"{capex+imports:.1f}".replace(".", ","),
                ha="center", fontsize=10)
    ax.set_xticks([0, 1], ["G1 national", "G2 Europa/Welt"])
    ax.set_ylabel("Mrd. EUR/a")
    ax.set_ylim(0, 15.5)
    ax.set_title("Jahreskosten 2050: Investitionen + Importe",
                 loc="left", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "kosten.svg", transparent=False)
    fig.savefig(FIG / "kosten.png", dpi=170, transparent=False)
    plt.close(fig)


def make_markdown(out: dict, sens: pd.DataFrame) -> None:
    lines = ["# Modellergebnisse", "",
             "Erzeugt von `modell.py`. Alle Werte TWh bzw. Mrd. EUR, gerundet.", ""]
    keys = list(next(iter(out.values())).keys())
    lines.append("| Kennzahl | G1 national | G2 Europa/Welt |")
    lines.append("|---|---:|---:|")
    for k in keys:
        lines.append(f"| {k} | {out['G1'][k]:.1f} | {out['G2'][k]:.1f} |")
    lines += ["", "## Sensitivitäten", "",
              "| Szenario | Fall | Winterlücke TWh | Stromimport TWh | Jahreskosten Mrd. EUR/a |",
              "|---|---|---:|---:|---:|"]
    for _, r in sens.iterrows():
        lines.append(f"| {r['Szenario']} | {r['Fall']} | {r['Winterlücke (TWh)']:.1f} | "
                     f"{r['Stromimport (TWh)']:.1f} | {r['Jahreskosten (Mrd. EUR/a)']:.1f} |")
    (HERE / "ergebnisse.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
