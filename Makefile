PYTHON ?= python
.PHONY: dev migrate test
dev:
	$(PYTHON) rakendus.py
migrate:
	$(PYTHON) -m alembic upgrade head
test:
	$(PYTHON) -m pytest -q
