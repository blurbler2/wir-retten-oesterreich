# Stündliche Dunkelflaute-Simulation

Wetter: Open-Meteo/ERA5 2024, 9 Standorte. Last/Wasser: synthetisch,
auf Jahreswerte kalibriert. Dispatch: siehe `stundensimulation.py`.

| Kennzahl | A Europa hilft (9 GW) | B Europa knapp (2 GW) | C Autarkie (0 GW) | D Kein H2 | E PV 31 / Wind 24 | H 15 GW Import | I 3 TWh H2 | J 15 GW + 3 TWh H2 | K Stress 14 d, 9 GW + 3 TWh | F Stress 14 d (2 GW) | G Stress 14 d (9 GW) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Last (TWh) | 131.2 | 131.2 | 131.2 | 131.2 | 131.2 | 131.2 | 131.2 | 131.2 | 132.3 | 132.3 | 132.3 |
| Erzeugung must-run (TWh) | 106.6 | 106.6 | 106.6 | 106.6 | 95.6 | 106.6 | 106.6 | 106.6 | 106.6 | 106.6 | 106.6 |
| Importe (TWh) | 16.4 | 5.0 | 0.0 | 17.9 | 20.0 | 19.6 | 15.7 | 18.6 | 16.4 | 5.0 | 17.1 |
| Exporte (TWh) | 6.8 | 6.8 | 6.8 | 8.6 | 2.6 | 6.8 | 6.3 | 6.3 | 6.9 | 7.5 | 7.5 |
| Abregelung (TWh) | 1.0 | 1.0 | 1.0 | 1.9 | 0.1 | 1.0 | 0.9 | 0.9 | 1.1 | 1.2 | 1.2 |
| Lastabwurf (TWh) | 3.4 | 14.8 | 19.8 | 3.7 | 4.3 | 0.2 | 3.1 | 0.1 | 4.4 | 17.0 | 4.8 |
| Stunden mit Lastabwurf | 1007.0 | 2294.0 | 2665.0 | 1091.0 | 1279.0 | 144.0 | 918.0 | 128.0 | 1096.0 | 2337.0 | 1169.0 |
| Max. Lastabwurf (GW) | 9.3 | 16.3 | 18.3 | 9.9 | 9.9 | 3.3 | 9.3 | 3.3 | 12.1 | 20.6 | 13.6 |
| Max. Residuallast (GW) | 20.6 | 20.6 | 20.6 | 20.6 | 20.6 | 20.6 | 20.6 | 20.6 | 24.4 | 24.4 | 24.4 |
| Schlimmste 7 Tage Defizit (TWh) | 2.3 | 2.3 | 2.3 | 2.3 | 2.4 | 2.3 | 2.3 | 2.3 | 3.4 | 3.4 | 3.4 |
| Schlimmste 14 Tage Defizit (TWh) | 4.3 | 4.3 | 4.3 | 4.3 | 4.5 | 4.3 | 4.3 | 4.3 | 6.7 | 6.7 | 6.7 |
| Dunkelflauten >24 h (CF<8%) | 5.0 | 5.0 | 5.0 | 5.0 | 10.0 | 5.0 | 5.0 | 5.0 | 6.0 | 6.0 | 6.0 |
| Dunkelflauten >48 h (CF<8%) | 0.0 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 0.0 | 0.0 | 1.0 | 1.0 | 1.0 |
| Längste Dunkelflaute (h) | 42.0 | 42.0 | 42.0 | 42.0 | 89.0 | 42.0 | 42.0 | 42.0 | 336.0 | 336.0 | 336.0 |
| Serien Residuallast >15 GW (>24h) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2.0 | 2.0 | 2.0 |
| Längste Serie >15 GW (h) | 17.0 | 17.0 | 17.0 | 17.0 | 18.0 | 17.0 | 17.0 | 17.0 | 212.0 | 212.0 | 212.0 |
| Min. Hydro-SOC (GWh) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Min. Batterie-SOC (GWh) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Min. H2-SOC (GWh) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| H2-Strom (TWh) | 1.8 | 1.8 | 1.8 | 0.0 | 1.5 | 1.8 | 2.8 | 2.8 | 2.9 | 1.8 | 1.8 |
