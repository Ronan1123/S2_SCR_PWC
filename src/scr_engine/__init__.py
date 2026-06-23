"""Solvency II SCR standard-formula engine.

The package is organised in three layers:

* :mod:`scr_engine.io` and :mod:`scr_engine.models` -- read and validate
  the Excel/CSV inputs into typed Pydantic structures.
* :mod:`scr_engine.modules` -- one self-contained calculator per SCR risk
  module, each implementing the :class:`scr_engine.base.RiskModule` interface.
* :mod:`scr_engine.aggregation` -- combine module results into the Basic SCR
  and final SCR using the regulatory correlation matrices.

The :mod:`scr_engine.runner` module wires these together into a single run.
"""

from __future__ import annotations

__version__ = "0.1.0"

__all__ = ["__version__"]
