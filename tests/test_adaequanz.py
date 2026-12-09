"""Prüft die 30-Jahre-Reserve-Antwort aus dem Sweep."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_reserve_minimum() -> None:
    s = pd.read_csv(ROOT / "03_Modell/reserve_summary.csv")
    ok = s[s["LOLE_max_h"] <= 3.0]
    assert not ok.empty
    assert int(ok["Reserve_GW"].min()) == 6
    assert int(ok.iloc[0]["Jahre_unter_3h"]) == 30
