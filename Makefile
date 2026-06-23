# Convenience wrapper around uv. Run `make help` to list targets.
.DEFAULT_GOAL := help
.PHONY: help install lock format lint type test check run app notebook docker clean

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

install: ## Create the dev environment
	uv sync --extra dev --extra app --extra notebooks

lock: ## Refresh uv.lock
	uv lock

format: ## Format with ruff
	uv run ruff format

lint: ## Lint with ruff (autofix)
	uv run ruff check --fix

type: ## Type-check with mypy (strict)
	uv run mypy

test: ## Run the test suite
	uv run pytest

check: ## Run all quality gates (CI parity)
	uv run ruff format --check
	uv run ruff check
	uv run mypy
	uv run pytest

run: ## Run the SCR model (CLI)
	uv run scr-run

app: ## Launch the Dash app
	uv run python -m apps.dash_app.app

notebook: ## Open the run-SCR marimo notebook
	uv run marimo edit notebooks/01_run_scr.py

docker: ## Build and run the app container
	docker compose up --build

clean: ## Remove caches and build artifacts
	rm -rf .ruff_cache .mypy_cache .pytest_cache htmlcov .coverage dist build
