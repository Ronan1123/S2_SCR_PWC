---
mode: agent
description: Add a brand-new SCR risk module end-to-end.
---
Add a new risk module `${input:module}` to the engine.

1. Add its `ModuleId` (and any `SubModuleId`s) to
   `src/scr_engine/models/taxonomy.py`, plus its entry in `MODULE_SUBMODULES`
   and, if it feeds the BSCR, `BSCR_MODULES`.
2. Add its correlation matrix to
   `src/scr_engine/config/params/correlations.yaml` and any factors to
   `shocks.yaml`, each with a regulation article comment.
3. Create `src/scr_engine/modules/${input:module}/` with `__init__.py` and
   `module.py` following the pattern in `modules/market/module.py`:
   pure sub-module functions + a `RiskModule` subclass that calls
   `modules._common.aggregate`.
4. Register the class in `src/scr_engine/modules/__init__.py`.
5. Add tests under `tests/modules/`.
6. Ensure ruff, mypy and pytest all pass.
