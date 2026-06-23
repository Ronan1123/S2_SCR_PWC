"""Counterparty default risk module (Art. 189-202).

Aggregates type 1 (rated, typically few) and type 2 (diversified, e.g.
receivables) exposures. Type 1 uses a loss-given-default / probability-of-
default approach; type 2 applies factors. Both sub-modules are stubs.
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


def type_1_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for type 1 exposures (Art. 192-200)."""
    raise NotImplementedError("Implement counterparty type 1 risk.")


def type_2_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for type 2 exposures (Art. 201-202)."""
    raise NotImplementedError("Implement counterparty type 2 risk.")


class CounterpartyRiskModule(RiskModule):
    """Aggregates type 1 and type 2 counterparty default charges."""

    module_id = ModuleId.COUNTERPARTY

    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Compute the type 1/type 2 charges and aggregate them."""
        charges = {
            SubModuleId.CD_TYPE_1: type_1_risk(inputs, self.params),
            SubModuleId.CD_TYPE_2: type_2_risk(inputs, self.params),
        }
        # Counterparty uses a fixed 0.75 correlation between type 1 and type 2;
        # represent it in correlations.yaml under a "counterparty" matrix when
        # implementing. For now reuse the generic aggregate with that matrix.
        return aggregate(self.module_id, "counterparty", charges, self.params)
