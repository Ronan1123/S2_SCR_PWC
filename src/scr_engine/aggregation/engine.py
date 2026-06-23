"""Aggregate module results into the Basic SCR (BSCR) and the final SCR.

The roll-up follows the standard formula (Art. 87, 103-104):

1. Aggregate the five BSCR modules (market, counterparty, life, health,
   non-life) with the BSCR correlation matrix.
2. Add the intangible-asset risk charge to the BSCR (outside the correlation).
3. Compute operational risk (needs the BSCR for its 30% cap).
4. Apply the loss-absorbing-capacity adjustment ``Adj``.
5. ``SCR = BSCR + SCR_op + Adj``.

:func:`compute_bscr` is pure and fully testable with synthetic numbers;
:func:`aggregate_scr` orchestrates the full roll-up for a real run.
"""

from __future__ import annotations

import datetime as dt
from collections.abc import Sequence

import numpy as np
from loguru import logger

from scr_engine.config.params_loader import ParameterPack
from scr_engine.maths import correlation_aggregate
from scr_engine.models.inputs import PortfolioInput
from scr_engine.models.results import ModuleResult, SCRResult
from scr_engine.models.taxonomy import BSCR_MODULES, ModuleId
from scr_engine.modules.operational.module import operational_charge


def compute_bscr(
    module_capital: dict[ModuleId, float],
    params: ParameterPack,
) -> float:
    """Compute the Basic SCR from module capital charges.

    Aggregates the five correlated BSCR modules and adds intangible-asset risk
    linearly (it sits outside the BSCR correlation).

    Args:
        module_capital: Mapping of module id to capital charge. Missing modules
            are treated as zero.
        params: Parameter pack containing the ``bscr`` correlation matrix.

    Returns:
        The Basic SCR.
    """
    order = tuple(m.value for m in BSCR_MODULES)
    vector = np.array(
        [module_capital.get(m, 0.0) for m in BSCR_MODULES], dtype=np.float64
    )
    corr = params.correlation("bscr").as_array(order=order)
    correlated = correlation_aggregate(vector, corr)
    intangibles = module_capital.get(ModuleId.INTANGIBLES, 0.0)
    return correlated + intangibles


def aggregate_scr(
    module_results: Sequence[ModuleResult],
    inputs: PortfolioInput,
    params: ParameterPack,
    *,
    valuation_date: dt.date,
    reporting_currency: str,
    adjustment: float = 0.0,
) -> SCRResult:
    """Aggregate module results into a complete :class:`SCRResult`.

    Args:
        module_results: Results of the BSCR modules and intangibles.
        inputs: Portfolio inputs (needed for the operational risk charge).
        params: The loaded regulatory parameter pack.
        valuation_date: Reporting date for the run.
        reporting_currency: ISO 4217 currency code.
        adjustment: Loss-absorbing-capacity adjustment (Adj), normally <= 0.

    Returns:
        The assembled SCR result.
    """
    module_capital = {r.module: r.capital for r in module_results}
    bscr = compute_bscr(module_capital, params)
    logger.info("BSCR = {:,.2f}", bscr)

    operational = operational_charge(inputs, params, bscr)
    scr = max(bscr + operational + adjustment, 0.0)
    logger.info("SCR = {:,.2f}", scr)

    return SCRResult(
        valuation_date=valuation_date,
        reporting_currency=reporting_currency,
        module_results=tuple(module_results),
        bscr=bscr,
        operational=operational,
        adjustment=adjustment,
        scr=scr,
    )
