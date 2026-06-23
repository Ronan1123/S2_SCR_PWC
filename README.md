# Solvency II SCR Model — Template Repository

A template for delivering a **Solvency II Solvency Capital Requirement (SCR)**
model as a clean Python package plus an interactive application. It reads
Excel/CSV inputs, computes each standard-formula risk module, and aggregates
them into the Basic SCR (BSCR) and the final SCR.

> **Status: scaffold.** Every risk sub-module is a typed stub that raises
> `NotImplementedError`. The surrounding architecture — IO, validation,
> taxonomy, correlation aggregation, app, notebooks, CI — is complete and
> tested. Implement the modules one at a time against the regulation.

## Why this layout

- **Importable engine, multiple front-ends.** All logic lives in the
  `scr_engine` package; the Dash app and marimo notebooks are thin consumers.
- **Regulation in data, not code.** Shocks, factors and correlation matrices
  live in versioned YAML (`src/scr_engine/config/params/`), so regulatory
  updates are auditable diffs rather than code changes.
- **One predictable shape per module.** A sub-module is a pure
  `(inputs, params) -> float` function; a module is a `RiskModule` subclass.
  This regularity is what makes the codebase easy for GitHub Copilot to extend.

## Tech stack

| Concern            | Choice                                   |
|--------------------|------------------------------------------|
| Packaging / envs   | **uv** (+ `uv.lock`)                      |
| Tabular data       | **Polars**, **DuckDB**                   |
| Numerics           | **NumPy**                                |
| Validation/config  | **Pydantic v2**, **pydantic-settings**  |
| Web app            | **Dash** + **Plotly**                    |
| Analyst notebooks  | **marimo**                               |
| Lint + format      | **Ruff**                                 |
| Type checking      | **mypy** (strict)                        |
| Tests              | **pytest** (+ coverage)                  |
| Deployment         | **Docker** (multi-stage, non-root)       |
| CI                 | GitHub Actions (ruff, mypy, pytest, gitleaks) |

No pandas, scikit-learn or chainladder — intentionally out of scope.

## Quick start

```bash
# 1. Install uv (https://docs.astral.sh/uv/), then create the environment:
uv sync --extra dev --extra app --extra notebooks

# 2. Quality gates
uv run ruff format
uv run ruff check
uv run mypy
uv run pytest

# 3. Install git hooks (optional but recommended)
uv run pre-commit install

# 4. Run the model (CLI) — needs data/input/manifest.yaml + files
uv run scr-run

# 5. Launch the app / a notebook
uv run python -m apps.dash_app.app
uv run marimo edit notebooks/01_run_scr.py
```

## Repository structure

```
src/scr_engine/
  base.py                 # RiskModule interface
  maths.py                # correlation_aggregate (the standard-formula sqrt)
  runner.py               # load -> calculate -> aggregate -> save
  config/                 # settings + YAML parameter pack (loader)
  io/                     # Polars/DuckDB readers + manifest loader
  models/                 # taxonomy, inputs, results (Pydantic)
  modules/<module>/       # one risk module each (market is the reference)
  aggregation/            # BSCR + SCR roll-up
apps/dash_app/            # multi-page Dash + Plotly app
notebooks/                # marimo reactive notebooks
data/{input,output}/      # gitignored; manifest-driven inputs
tests/                    # pytest, mirrors src/
.github/                  # Copilot instructions, prompts, CI
```

## How to implement a module

1. Open `src/scr_engine/modules/<module>/module.py`. Each sub-module function
   has a signature and a Delegated Regulation (EU) 2015/35 article reference.
2. Read inputs via `inputs.table("<name>")` and parameters via
   `params.params["<module>"]` / `params.correlation("<name>")`.
3. Return a non-negative capital charge. The module class aggregates the
   sub-charges via the correlation matrix automatically.
4. Add a test under `tests/modules/`. Keep ruff/mypy/pytest green.

The Copilot prompt files in `.github/prompts/` automate this:
`implement-submodule.prompt.md` and `add-module.prompt.md`.

## Inputs

Place data files and a `manifest.yaml` in `data/input/` (see `data/README.md`
and `data/input/manifest.example.yaml`). The manifest maps logical table names
to files/sheets, decoupling the engine from any particular file layout.

## Regulatory parameters

`src/scr_engine/config/params/correlations.yaml` and `shocks.yaml` hold the
correlation matrices and factors. The BSCR matrix reproduces Annex IV; the
sub-module matrices and all shock values are **placeholders** to be completed
and validated against the current applicable regulation before production use.

## Security & data handling

- Real solvency/policyholder data and secrets are never committed
  (`.gitignore`, `.env.example`, gitleaks in CI and pre-commit).
- The Docker image runs as a non-root user from a minimal base.
- Dependencies are pinned via `uv.lock`; Dependabot proposes weekly updates.

## License

Proprietary — internal template. Update `LICENSE` to suit your organisation.
EOF
