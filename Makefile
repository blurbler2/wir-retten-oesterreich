UV ?= uv

.PHONY: all sync check sim test clean

all: check sim test

sync:
	$(UV) sync

check:
	$(UV) run python tests/check_konsistenz.py

sim:
	$(UV) run python 03_Modell/modell.py
	$(UV) run python 03_Modell/stundensimulation.py

sim-voll:
	$(UV) run python 03_Modell/stundensimulation.py --jahre 1995-2024

wp:
	$(UV) run python 03_Modell/wp_spitze.py --jahre 1995-2024

adaequanz:
	$(UV) run python 03_Modell/adaequanz_analyse.py --jahre 1995-2024

hydro:
	$(UV) run python 03_Modell/hydro_sensitivitaet.py --jahre 1995-2024

dashboard-data:
	$(UV) run python 03_Modell/dashboard_data.py

test:
	$(UV) run pytest

clean:
	rm -rf .pytest_cache **/__pycache__
