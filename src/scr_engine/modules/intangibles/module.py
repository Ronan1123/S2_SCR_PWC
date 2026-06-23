"""Intangible asset risk module (Art. 203).

A single-charge module (no sub-modules): a fixed factor applied to the value
of intangible assets. Stub.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from scr_engine.base import RiskModule
from scr_engine.models.results import ModuleResult
from scr_engine.models.taxonomy import ModuleId

if TYPE_CHECKING:
    from scr_engine.models.inputs import PortfolioInput


class IntangiblesRiskModule(RiskModule):
    """Capital charge for intangible asset risk (Art. 203)."""

    module_id = ModuleId.INTANGIBLES

    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Apply the intangible-asset factor to the intangibles value."""
        raise NotImplementedError("Implement intangible asset risk.")
