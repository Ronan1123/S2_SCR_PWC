# Contributing

## Setup
```bash
uv sync --extra dev --extra app --extra notebooks
uv run pre-commit install
```

## Before opening a PR
All of the following must pass (CI enforces them):
```bash
uv run ruff format --check
uv run ruff check
uv run mypy
uv run pytest
```

## Conventions
- Python 3.11+, `from __future__ import annotations`, full type hints and
  Google-style docstrings on public APIs.
- Regulatory parameters go in `src/scr_engine/config/params/*.yaml` (with an
  article reference), never hard-coded in Python.
- One sub-module = one pure `(inputs, params) -> float` function, with a test.
- Conventional Commit messages are encouraged (e.g. `feat(market): equity risk`).

See `AGENTS.md` and `.github/copilot-instructions.md` for the full rules.
