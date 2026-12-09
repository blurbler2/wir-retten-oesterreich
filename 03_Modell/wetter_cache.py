#!/usr/bin/env python3
"""Lädt ERA5-Stundendaten für die angegebenen Jahre in den Parquet-Cache.
Beispiel: uv run python 03_Modell/wetter_cache.py --jahre 1995-2023
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stundensimulation import fetch_weather, parse_years  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jahre", default="1995-2023")
    args = parser.parse_args()
    for year in parse_years(args.jahre):
        t0 = time.time()
        df = fetch_weather(year)
        print(f"{year}: {len(df)} h ({time.time()-t0:.1f}s)")
        time.sleep(2)


if __name__ == "__main__":
    main()
