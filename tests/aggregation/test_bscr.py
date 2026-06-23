"""Tests for the BSCR aggregation."""

from __future__ import annotations

import pytest

from scr_engine.aggregation.engine import compute_bscr
from scr_engine.config.params_loader import ParameterPack
from scr_engine.models.taxonomy import ModuleId


def test_compute_bscr_single_module(params: ParameterPack) -> None:
    # With only market non-zero, BSCR equals the market charge.
    bscr = compute_bscr({ModuleId.MARKET: 500.0}, params)
    assert bscr == pytest.approx(500.0)


def test_compute_bscr_adds_intangibles_linearly(params: ParameterPack) -> None:
    base = compute_bscr({ModuleId.MARKET: 500.0}, params)
    with_intangibles = compute_bscr(
        {ModuleId.MARKET: 500.0, ModuleId.INTANGIBLES: 100.0}, params
    )
    assert with_intangibles == pytest.approx(base + 100.0)


def test_compute_bscr_diversifies(params: ParameterPack) -> None:
    # Two correlated modules give less than their linear sum.
    bscr = compute_bscr(
        {ModuleId.MARKET: 300.0, ModuleId.LIFE: 300.0}, params
    )
    assert bscr < 600.0
    assert bscr > 300.0


def test_compute_bscr_empty_is_zero(params: ParameterPack) -> None:
    assert compute_bscr({}, params) == pytest.approx(0.0)
