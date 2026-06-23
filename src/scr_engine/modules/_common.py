"""Shared helpers for risk modules that aggregate sub-modules.

Most modules follow the same shape: compute a capital charge per sub-module,
then aggregate them with the module's correlation matrix. :func:`aggregate`
captures that pattern so individual modules stay focused on the sub-module
maths.
"""

from __future__ import annotations

import numpy as np

from scr_engine.config.params_loader import ParameterPack
from scr_engine.maths import correlation_aggregate
from scr_engine.models.results import ModuleResult, SubResult
from scr_engine.models.taxonomy import ModuleId, SubModuleId


def aggregate(
    module_id: ModuleId,
    correlation_name: str,
    charges: dict[SubModuleId, float],
    params: ParameterPack,
) -> ModuleResult:
    """Aggregate sub-module charges into a :class:`ModuleResult`.

    Args:
        module_id: The module being computed.
        correlation_name: Name of the correlation matrix in the parameter pack.
        charges: Mapping of sub-module id to its (non-negative) capital charge.
        params: The loaded regulatory parameter pack.

    Returns:
        The module result with the aggregated capital and sub-results attached.
    """
    matrix = params.correlation(correlation_name)
    order = tuple(s.value for s in charges)
    vector = np.array([charges[s] for s in charges], dtype=np.float64)
    corr = matrix.as_array(order=order)
    capital = correlation_aggregate(vector, corr)
    sub_results = tuple(
        SubResult(sub_module=sub, capital=value) for sub, value in charges.items()
    )
    return ModuleResult(module=module_id, capital=capital, sub_results=sub_results)
