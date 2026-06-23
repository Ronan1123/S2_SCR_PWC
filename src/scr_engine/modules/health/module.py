"""Health underwriting risk module (Art. 144-163).

Three sub-modules: SLT health (similar to life techniques), NSLT health
(similar to non-life techniques) and health catastrophe. All are stubs.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from scr_engine.base import RiskModule
from scr_engine.config.params_loader import ParameterPack
from scr_engine.models.results import ModuleResult
from scr_engine.models.taxonomy import ModuleId, SubModuleId
from scr_engine.modules._common import aggregate

if TYPE_CHECKING:
    from scr_engine.models.inputs import PortfolioInput


def slt_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """SLT health risk (Art. 151-155)."""
    raise NotImplementedError("Implement SLT health risk.")


def nslt_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """NSLT health risk (Art. 148-150)."""
    raise NotImplementedError("Implement NSLT health risk.")


def catastrophe_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Health catastrophe risk (Art. 159-163)."""
    raise NotImplementedError("Implement health catastrophe risk.")


class HealthRiskModule(RiskModule):
    """Aggregates the three health underwriting sub-modules."""

    module_id = ModuleId.HEALTH

    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Compute each health sub-module charge and aggregate them."""
        charges = {
            SubModuleId.HEALTH_SLT: slt_risk(inputs, self.params),
            SubModuleId.HEALTH_NSLT: nslt_risk(inputs, self.params),
            SubModuleId.HEALTH_CATASTROPHE: catastrophe_risk(inputs, self.params),
        }
        return aggregate(self.module_id, "health", charges, self.params)
