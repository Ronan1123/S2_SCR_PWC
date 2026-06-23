"""Life underwriting risk module (Art. 136-143).

Seven sub-modules: mortality, longevity, disability/morbidity, lapse,
expense, revision and life catastrophe. All are stubs.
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


def mortality_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Mortality risk (Art. 137)."""
    raise NotImplementedError("Implement life mortality risk.")


def longevity_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Longevity risk (Art. 138)."""
    raise NotImplementedError("Implement life longevity risk.")


def disability_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Disability-morbidity risk (Art. 139)."""
    raise NotImplementedError("Implement life disability/morbidity risk.")


def lapse_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Lapse risk (Art. 142)."""
    raise NotImplementedError("Implement life lapse risk.")


def expense_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Expense risk (Art. 140)."""
    raise NotImplementedError("Implement life expense risk.")


def revision_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Revision risk (Art. 141)."""
    raise NotImplementedError("Implement life revision risk.")


def catastrophe_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Life catastrophe risk (Art. 143)."""
    raise NotImplementedError("Implement life catastrophe risk.")


class LifeRiskModule(RiskModule):
    """Aggregates the seven life underwriting sub-modules."""

    module_id = ModuleId.LIFE

    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Compute each life sub-module charge and aggregate them."""
        charges = {
            SubModuleId.LIFE_MORTALITY: mortality_risk(inputs, self.params),
            SubModuleId.LIFE_LONGEVITY: longevity_risk(inputs, self.params),
            SubModuleId.LIFE_DISABILITY: disability_risk(inputs, self.params),
            SubModuleId.LIFE_LAPSE: lapse_risk(inputs, self.params),
            SubModuleId.LIFE_EXPENSE: expense_risk(inputs, self.params),
            SubModuleId.LIFE_REVISION: revision_risk(inputs, self.params),
            SubModuleId.LIFE_CATASTROPHE: catastrophe_risk(inputs, self.params),
        }
        return aggregate(self.module_id, "life", charges, self.params)
