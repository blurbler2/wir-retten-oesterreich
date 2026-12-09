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

test:
	$(UV) run pytest

clean:
	rm -rf .pytest_cache **/__pycache__
