# Dashboard (GitHub Pages)

Statisches, mobil bedienbares Dashboard für das Adäquanzmodell.
Die Daten sind ein exaktes Grid (keine Interpolation): PV 31/38/45 TWh,
Wind 24/28/32 TWh, Kuppel 9/12/15 GW, Reserve 0/3/6 GW, H₂ 1,5/3 TWh,
30 ERA5-Jahre.

## Lokal

```bash
uv run python 03_Modell/dashboard_data.py
cd dashboard && python3 -m http.server 8000
# http://localhost:8000
```

`data.json` ist committed; `dashboard_data.py` nur bei Modelländerungen neu laufen lassen.

## GitHub Pages

Workflow `.github/workflows/pages.yml` veröffentlicht `dashboard/` als Pages-Artefakt.
Nach dem Push: Repo → Settings → Pages → Source: GitHub Actions.
