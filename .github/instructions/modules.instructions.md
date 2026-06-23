---
applyTo: "src/scr_engine/modules/**/*.py"
---
# Implementing risk modules

- A sub-module is a pure function:
  `def <name>_risk(inputs: PortfolioInput, params: ParameterPack) -> float:`
  returning a single non-negative capital charge.
- The module class subclasses `RiskModule`, sets `module_id`, and in
  `calculate()` builds a `{SubModuleId: charge}` dict then calls
  `scr_engine.modules._common.aggregate(...)`.
- Read parameters from `params.params["<module>"]` and correlation matrices
  from `params.correlation("<name>")`. Never hard-code shocks.
- Read input tables via `inputs.table("<logical_name>")` (Polars). Validate
  required columns; raise a clear error if missing.
- Cite the relevant Delegated Regulation (EU) 2015/35 article in the docstring.
- Add a focused test under `tests/modules/` for every sub-module you implement.
