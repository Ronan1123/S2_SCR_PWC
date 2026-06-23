"""Tests for the module registry and the stub contract."""

from __future__ import annotations

import datetime as dt

import polars as pl
import pytest

from scr_engine.base import RiskModule
from scr_engine.config.params_loader import ParameterPack
from scr_engine.models.inputs import PortfolioInput
from scr_engine.models.taxonomy import ModuleId
from scr_engine.modules import build_modules


@pytest.fixture
def empty_inputs() -> PortfolioInput:
    return PortfolioInput(
        valuation_date=dt.date(2025, 12, 31),
        reporting_currency="EUR",
        tables={"dummy": pl.DataFrame({"x": [1]})},
    )


def test_registry_covers_every_module(params: ParameterPack) -> None:
    modules = build_modules(params)
    assert set(modules) == set(ModuleId)


def test_every_module_is_a_riskmodule(params: ParameterPack) -> None:
    for module_id, module in build_modules(params).items():
        assert isinstance(module, RiskModule)
        assert module.module_id is module_id


def test_stub_modules_raise_not_implemented(
    params: ParameterPack, empty_inputs: PortfolioInput
) -> None:
    for module in build_modules(params).values():
        with pytest.raises(NotImplementedError):
            module.calculate(empty_inputs)
