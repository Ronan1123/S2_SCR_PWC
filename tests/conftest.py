"""Shared pytest fixtures."""

from __future__ import annotations

from pathlib import Path

import pytest

from scr_engine.config.params_loader import ParameterPack, load_parameter_pack

_PARAMS_DIR = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "scr_engine"
    / "config"
    / "params"
)


@pytest.fixture(scope="session")
def params() -> ParameterPack:
    """The real parameter pack loaded from the repo's config/params dir."""
    return load_parameter_pack(_PARAMS_DIR)
