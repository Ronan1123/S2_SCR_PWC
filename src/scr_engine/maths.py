"""Shared mathematical helpers used across modules and aggregation.

The central operation in the standard formula is the correlation aggregation

    SCR = sqrt( sum_i sum_j Corr(i, j) * SCR_i * SCR_j )

implemented here as :func:`correlation_aggregate`.
"""

from __future__ import annotations

import numpy as np
import numpy.typing as npt

FloatArray = npt.NDArray[np.float64]


def correlation_aggregate(
    charges: FloatArray,
    correlation: FloatArray,
) -> float:
    """Aggregate capital charges using a correlation matrix.

    Computes ``sqrt(charges^T @ correlation @ charges)``, the standard-formula
    aggregation used for sub-modules into modules and modules into the BSCR.

    Args:
        charges: 1-D vector of capital charges, aligned to ``correlation``.
        correlation: Square correlation matrix aligned to ``charges``.

    Returns:
        The aggregated capital charge (non-negative).

    Raises:
        ValueError: If shapes are inconsistent.
    """
    charges = np.asarray(charges, dtype=np.float64).ravel()
    correlation = np.asarray(correlation, dtype=np.float64)
    n = charges.shape[0]
    if correlation.shape != (n, n):
        msg = (
            f"Correlation matrix shape {correlation.shape} does not match "
            f"charge vector length {n}."
        )
        raise ValueError(msg)
    variance = float(charges @ correlation @ charges)
    # Clamp tiny negative values arising from floating-point error.
    return float(np.sqrt(max(variance, 0.0)))


def net_of_diversification(
    charges: FloatArray,
    correlation: FloatArray,
) -> float:
    """Return the diversification benefit (sum of charges minus aggregate).

    Args:
        charges: 1-D vector of capital charges.
        correlation: Correlation matrix aligned to ``charges``.

    Returns:
        The (non-negative) diversification benefit.
    """
    charges = np.asarray(charges, dtype=np.float64).ravel()
    return float(charges.sum()) - correlation_aggregate(charges, correlation)
