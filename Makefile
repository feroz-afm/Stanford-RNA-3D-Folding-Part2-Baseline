.PHONY: install dev data eda predict evaluate test lint clean

install:
	pip install -r requirements.txt

dev:
	pip install -r requirements-dev.txt

data:
	bash scripts/download_data.sh

eda:
	python scripts/eda.py

predict:
	python scripts/predict.py

evaluate:
	python scripts/evaluate.py

test:
	python -m pytest -q

lint:
	ruff check src scripts tests

clean:
	rm -rf outputs .pytest_cache
