"""Risk-module registry.

Every top-level SCR module is registered here so the runner can build and
execute them generically. To add or replace a module, implement a
:class:`~scr_engine.base.RiskModule` subclass and add it to ``_MODULE_CLASSES``.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from scr_engine.base import RiskModule
from scr_engine.models.taxonomy import ModuleId
from scr_engine.modules.counterparty import CounterpartyRiskModule
from scr_engine.modules.health import HealthRiskModule
from scr_engine.modules.intangibles import IntangiblesRiskModule
from scr_engine.modules.life import LifeRiskModule
from scr_engine.modules.market import MarketRiskModule
from scr_engine.modules.non_life import NonLifeRiskModule
from scr_engine.modules.operational import OperationalRiskModule

if TYPE_CHECKING:
    from scr_engine.config.params_loader import ParameterPack

# Ordered registry of module id -> implementing class.
_MODULE_CLASSES: dict[ModuleId, type[RiskModule]] = {
    ModuleId.MARKET: MarketRiskModule,
    ModuleId.COUNTERPARTY: CounterpartyRiskModule,
    ModuleId.LIFE: LifeRiskModule,
    ModuleId.HEALTH: HealthRiskModule,
    ModuleId.NON_LIFE: NonLifeRiskModule,
    ModuleId.INTANGIBLES: IntangiblesRiskModule,
    ModuleId.OPERATIONAL: OperationalRiskModule,
}


def build_modules(params: "ParameterPack") -> dict[ModuleId, RiskModule]:
    """Instantiate every registered risk module with the parameter pack.

    Args:
        params: The loaded regulatory parameter pack.

    Returns:
        Mapping of module id to a ready-to-run module instance.
    """
    return {mid: cls(params) for mid, cls in _MODULE_CLASSES.items()}


__all__ = [
    "CounterpartyRiskModule",
    "HealthRiskModule",
    "IntangiblesRiskModule",
    "LifeRiskModule",
    "MarketRiskModule",
    "NonLifeRiskModule",
    "OperationalRiskModule",
    "build_modules",
]
