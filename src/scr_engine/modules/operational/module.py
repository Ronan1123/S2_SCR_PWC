"""Operational risk module (Art. 204).

Operational risk depends on the BSCR (it is capped at 30% of BSCR) and on
earned premiums / technical provisions. Because it needs the BSCR, it is the
one module the aggregation engine evaluates *after* the BSCR is known, by
calling :func:`operational_charge` directly rather than via :meth:`calculate`.
The :class:`OperationalRiskModule` class is provided for taxonomy completeness.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from scr_engine.config.params_loader import ParameterPack
from scr_engine.base import RiskModule
from scr_engine.models.results import ModuleResult
from scr_engine.models.taxonomy import ModuleId

if TYPE_CHECKING:
    from scr_engine.models.inputs import PortfolioInput


def operational_charge(
    inputs: "PortfolioInput",
    params: ParameterPack,
    bscr: float,
) -> float:
    """Operational risk charge given the BSCR (Art. 204).

    Args:
        inputs: Validated portfolio inputs (premiums, technical provisions).
        params: Parameter pack (factors and the BSCR cap).
        bscr: The Basic SCR, used to apply the 30% cap.

    Returns:
        The operational risk capital charge.
    """
    raise NotImplementedError("Implement operational risk charge.")


class OperationalRiskModule(RiskModule):
    """Operational risk. See :func:`operational_charge` (needs the BSCR)."""

    module_id = ModuleId.OPERATIONAL

    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Not used directly: operational risk is evaluated post-BSCR."""
        raise NotImplementedError(
            "Operational risk is computed by the aggregator via "
            "operational_charge(); it depends on the BSCR."
        )
