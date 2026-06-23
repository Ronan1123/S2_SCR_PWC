"""Non-life underwriting risk module (Art. 114-135).

Three sub-modules: premium & reserve, lapse and non-life catastrophe.
All are stubs.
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


def premium_reserve_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Premium and reserve risk (Art. 115-117)."""
    raise NotImplementedError("Implement non-life premium & reserve risk.")


def lapse_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Non-life lapse risk (Art. 118)."""
    raise NotImplementedError("Implement non-life lapse risk.")


def catastrophe_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Non-life catastrophe risk (Art. 119-135)."""
    raise NotImplementedError("Implement non-life catastrophe risk.")


class NonLifeRiskModule(RiskModule):
    """Aggregates the three non-life underwriting sub-modules."""

    module_id = ModuleId.NON_LIFE

    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Compute each non-life sub-module charge and aggregate them."""
        charges = {
            SubModuleId.NL_PREMIUM_RESERVE: premium_reserve_risk(inputs, self.params),
            SubModuleId.NL_LAPSE: lapse_risk(inputs, self.params),
            SubModuleId.NL_CATASTROPHE: catastrophe_risk(inputs, self.params),
        }
        return aggregate(self.module_id, "non_life", charges, self.params)
