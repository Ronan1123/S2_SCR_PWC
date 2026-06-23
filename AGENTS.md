# AGENTS.md

Guidance for AI coding agents (GitHub Copilot, and any agent honouring the
AGENTS.md convention) working in this repository. This complements
`.github/copilot-instructions.md`, which holds the detailed rules.

## What this project is
A Solvency II SCR standard-formula engine in Python. Inputs are Excel/CSV;
outputs are the per-module capital charges, the Basic SCR and the final SCR.

## Environment & commands
This project uses **uv**. Common tasks:

```bash
uv sync --extra dev --extra app --extra notebooks   # create the env
uv run ruff format                                  # format
uv run ruff check --fix                             # lint
uv run mypy                                          # type-check (strict)
uv run pytest                                        # tests
uv run scr-run                                       # run the model (CLI)
uv run python -m apps.dash_app.app                   # Dash app
uv run marimo edit notebooks/01_run_scr.py           # marimo notebook
```

## Conventions (must follow)
- Python 3.11+, `from __future__ import annotations`, full type hints,
  Google-style docstrings.
- Ruff for format+lint; mypy strict; pytest for tests.
- Regulatory parameters live in `src/scr_engine/config/params/*.yaml`, never in
  Python. Cite Delegated Regulation (EU) 2015/35 articles in comments.
- Tabular data: Polars (+ DuckDB for SQL). Linear algebra: NumPy. Validation:
  Pydantic v2. Do not add pandas, scikit-learn or chainladder.
- A sub-module is a pure `(inputs, params) -> float` function; a module is a
  `RiskModule` subclass registered in `scr_engine/modules/__init__.py`.

## Safety
- Never commit real policyholder/solvency data. `data/input` and `data/output`
  are gitignored.
- Never commit secrets; use `.env` (gitignored), see `.env.example`.

## Definition of done
ruff (format+check), mypy and pytest all green, with tests covering new logic.
