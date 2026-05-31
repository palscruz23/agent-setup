PYTHON ?= python3
VENV := .venv
PY := $(VENV)/bin/python

.PHONY: setup run-api check clean

setup:
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install --upgrade pip

run-api:
	$(PYTHON) api/server.py

check:
	$(PYTHON) scripts/validate_workspace.py

clean:
	rm -rf $(VENV) __pycache__ api/__pycache__ scripts/__pycache__
