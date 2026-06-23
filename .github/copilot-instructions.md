# GitHub Copilot — repository instructions

This repository is a **Solvency II SCR standard-formula model**: a Python
package (`scr_engine`) that reads Excel/CSV inputs, computes each SCR risk
module, and aggregates them into the BSCR and final SCR. Two front-ends consume
the engine: a Dash + Plotly app (`apps/dash_app`) and marimo notebooks
(`notebooks/`).

## Golden rules
- Target **Python 3.11+**. Use modern typing (`X | None`, `list[str]`,
  `StrEnum`) and add `from __future__ import annotations` to every module.
- **Type everything.** Public functions and methods have full type hints and
  Google-style docstrings. The project runs `mypy --strict`; do not introduce
  `Any` or `# type: ignore` without a written reason.
- **Format & lint with Ruff.** Run `uv run ruff format` and
  `uv run ruff check --fix`. Do not hand-format or add black/isort.
- **Use the existing patterns.** A new risk sub-module is a small pure function
  `(inputs: PortfolioInput, params: ParameterPack) -> float`. A new module is a
  `RiskModule` subclass registered in `scr_engine/modules/__init__.py`.
- **No regulatory numbers in code.** Shocks, factors and correlation matrices
  live in `src/scr_engine/config/params/*.yaml`. Read them via the
  `ParameterPack`; never hard-code them in Python.
- **Data libraries:** prefer Polars for tabular work and DuckDB for set-based
  queries. Use NumPy for the linear algebra. Do **not** add pandas,
  scikit-learn or chainladder.
- **Validation:** all external input crosses a Pydantic v2 boundary
  (`scr_engine.models`). Keep result models frozen and capital charges
  non-negative.

## Project layout
- `src/scr_engine/base.py` — the `RiskModule` interface.
- `src/scr_engine/models/` — Pydantic taxonomy, inputs and results.
- `src/scr_engine/io/` — Polars/DuckDB readers + manifest-driven loader.
- `src/scr_engine/modules/<module>/module.py` — one risk module each.
- `src/scr_engine/aggregation/engine.py` — BSCR + SCR roll-up.
- `src/scr_engine/maths.py` — `correlation_aggregate` (the standard-formula sqrt).
- `tests/` — pytest, mirrors `src/`.

## Definition of done for any change
1. `uv run ruff format` and `uv run ruff check` are clean.
2. `uv run mypy` passes (strict).
3. `uv run pytest` passes with meaningful tests for new logic.
4. New regulatory parameters are added to YAML, not Python, with an article
   reference in a comment.
