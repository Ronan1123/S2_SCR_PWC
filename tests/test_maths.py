"""Tests for the correlation-aggregation maths."""

from __future__ import annotations

import math

import numpy as np
import pytest

from scr_engine.maths import correlation_aggregate, net_of_diversification


def test_identity_correlation_is_euclidean_norm() -> None:
    charges = np.array([3.0, 4.0])
    corr = np.eye(2)
    assert correlation_aggregate(charges, corr) == pytest.approx(5.0)


def test_full_correlation_is_linear_sum() -> None:
    charges = np.array([10.0, 20.0, 30.0])
    corr = np.ones((3, 3))
    assert correlation_aggregate(charges, corr) == pytest.approx(60.0)


def test_diversification_benefit_non_negative() -> None:
    charges = np.array([100.0, 50.0])
    corr = np.array([[1.0, 0.25], [0.25, 1.0]])
    benefit = net_of_diversification(charges, corr)
    assert benefit > 0.0
    assert benefit == pytest.approx(150.0 - correlation_aggregate(charges, corr))


def test_known_two_factor_value() -> None:
    charges = np.array([100.0, 100.0])
    corr = np.array([[1.0, 0.5], [0.5, 1.0]])
    # sqrt(100^2 + 100^2 + 2*0.5*100*100) = sqrt(30000)
    assert correlation_aggregate(charges, corr) == pytest.approx(math.sqrt(30000.0))


def test_shape_mismatch_raises() -> None:
    with pytest.raises(ValueError, match="does not match"):
        correlation_aggregate(np.array([1.0, 2.0]), np.eye(3))
