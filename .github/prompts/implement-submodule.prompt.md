---
mode: agent
description: Implement a Solvency II SCR sub-module from its stub.
---
Implement the risk sub-module named `${input:submodule}` in
`src/scr_engine/modules/${input:module}/module.py`.

Steps:
1. Read the existing stub function signature and its Delegated Regulation
   article reference. Keep the signature
   `(inputs: PortfolioInput, params: ParameterPack) -> float`.
2. Identify the input table(s) needed and read them via `inputs.table(...)`.
   Validate required columns; raise a clear error if absent.
3. Pull all shocks/factors from `params.params["${input:module}"]` — never
   hard-code regulatory numbers. If a needed parameter is missing from
   `src/scr_engine/config/params/shocks.yaml`, add it there with an article
   comment.
4. Compute the capital charge with NumPy/Polars; return a non-negative float.
5. Add a deterministic test in `tests/modules/` with a hand-computed expected
   value.
6. Run `uv run ruff format`, `uv run ruff check --fix`, `uv run mypy`,
   `uv run pytest` and ensure all pass.
