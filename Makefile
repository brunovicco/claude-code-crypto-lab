.PHONY: install test lint format typecheck check api sample-report clean

install:
	python -m pip install --upgrade pip
	python -m pip install -e '.[dev,mcp]'

test:
	pytest

lint:
	ruff check .

format:
	ruff format .

typecheck:
	mypy src

check: lint typecheck test

api:
	uvicorn crypto_claude_lab.api:app --reload

sample-report:
	mkdir -p reports
	crypto-lab report --portfolio-file data/sample_portfolio.json --output reports/sample-report.md

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache reports htmlcov .coverage
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
