"""Result models produced by sub-modules, modules and the full SCR run.

All capital figures are expressed as a positive capital requirement in the
reporting currency (i.e. a loss/charge is a positive number).
"""

from __future__ import annotations

import datetime as dt

from pydantic import BaseModel, ConfigDict, Field

from scr_engine.models.taxonomy import ModuleId, SubModuleId


class SubResult(BaseModel):
    """Capital charge for a single risk sub-module."""

    model_config = ConfigDict(frozen=True)

    sub_module: SubModuleId
    capital: float = Field(
        ..., ge=0.0, description="Capital requirement for the sub-module."
    )
    detail: dict[str, float] = Field(
        default_factory=dict,
        description="Optional breakdown (e.g. per shock scenario or per asset).",
    )


class ModuleResult(BaseModel):
    """Aggregated capital charge for a top-level risk module."""

    model_config = ConfigDict(frozen=True)

    module: ModuleId
    capital: float = Field(
        ..., ge=0.0, description="Net capital requirement for the module."
    )
    sub_results: tuple[SubResult, ...] = Field(default_factory=tuple)

    def sub_capital(self) -> dict[SubModuleId, float]:
        """Return a mapping of sub-module id to its capital charge."""
        return {s.sub_module: s.capital for s in self.sub_results}


class SCRResult(BaseModel):
    """The complete result of an SCR run."""

    model_config = ConfigDict(frozen=True)

    valuation_date: dt.date
    reporting_currency: str
    module_results: tuple[ModuleResult, ...]
    bscr: float = Field(..., ge=0.0, description="Basic SCR.")
    operational: float = Field(default=0.0, ge=0.0)
    adjustment: float = Field(
        default=0.0,
        description=(
            "Loss-absorbing capacity of technical provisions and deferred "
            "taxes (Adj). Conventionally negative (a relief)."
        ),
    )
    scr: float = Field(..., ge=0.0, description="Final Solvency Capital Requirement.")

    def module_capital(self) -> dict[ModuleId, float]:
        """Return a mapping of module id to its capital charge."""
        return {m.module: m.capital for m in self.module_results}
