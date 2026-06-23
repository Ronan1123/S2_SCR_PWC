"""Market risk module (reference implementation pattern).

This module is the canonical example of the engine's module shape. Each
sub-module is a small, separately-testable function that takes the validated
inputs and the parameter pack and returns a single capital charge. The module
class wires the sub-module charges together via the market correlation matrix.

All sub-module bodies are stubs that raise :class:`NotImplementedError`. Fill
them in one at a time; the surrounding structure, types and aggregation are
already in place.

Reference: Delegated Regulation (EU) 2015/35, Articles 164-188.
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


def interest_rate_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for interest-rate risk (Art. 165-167).

    The binding scenario (up vs down) also determines the correlation
    parameter ``A`` used when aggregating market sub-modules; surface that
    decision from here when implementing.
    """
    raise NotImplementedError("Implement interest-rate risk sub-module.")


def equity_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for equity risk, type 1 + type 2 (Art. 168-173)."""
    raise NotImplementedError("Implement equity risk sub-module.")


def property_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for property risk (Art. 174)."""
    raise NotImplementedError("Implement property risk sub-module.")


def spread_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for spread risk on bonds, securitisations and CDs (Art. 175-181)."""
    raise NotImplementedError("Implement spread risk sub-module.")


def currency_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for currency risk (Art. 188)."""
    raise NotImplementedError("Implement currency risk sub-module.")


def concentration_risk(inputs: "PortfolioInput", params: ParameterPack) -> float:
    """Capital charge for market risk concentrations (Art. 182-187)."""
    raise NotImplementedError("Implement market concentration risk sub-module.")


class MarketRiskModule(RiskModule):
    """Aggregates the six market-risk sub-modules into a module charge."""

    module_id = ModuleId.MARKET

    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Compute each market sub-module charge and aggregate them."""
        charges = {
            SubModuleId.MKT_INTEREST_RATE: interest_rate_risk(inputs, self.params),
            SubModuleId.MKT_EQUITY: equity_risk(inputs, self.params),
            SubModuleId.MKT_PROPERTY: property_risk(inputs, self.params),
            SubModuleId.MKT_SPREAD: spread_risk(inputs, self.params),
            SubModuleId.MKT_CURRENCY: currency_risk(inputs, self.params),
            SubModuleId.MKT_CONCENTRATION: concentration_risk(inputs, self.params),
        }
        return aggregate(self.module_id, "market", charges, self.params)
