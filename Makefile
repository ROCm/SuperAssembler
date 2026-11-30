# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

VENV = .venv
PYTHON = $(VENV)/bin/python
PIP = $(VENV)/bin/pip

.PHONY: setup-venv lint type-check install-hooks

setup-venv:
	python3.12 -m venv $(VENV)
	$(PIP) install -e ".[dev,rtc,test,experimental,samples]"

install-hooks:
	$(VENV)/bin/pre-commit install

lint:
	$(VENV)/bin/ruff check .

type-check:
	$(VENV)/bin/pyright