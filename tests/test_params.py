"""Tests for the regulatory parameter pack loading and validation."""

from __future__ import annotations

import numpy as np
import pytest

from scr_engine.config.params_loader import CorrelationMatrix, ParameterPack
from scr_engine.models.taxonomy import BSCR_MODULES


def test_bscr_matrix_present_and_well_formed(params: ParameterPack) -> None:
    bscr = params.correlation("bscr")
    arr = bscr.as_array()
    assert arr.shape == (len(BSCR_MODULES), len(BSCR_MODULES))
    assert np.allclose(arr, arr.T)
    assert np.allclose(np.diag(arr), 1.0)


def test_as_array_reorder(params: ParameterPack) -> None:
    bscr = params.correlation("bscr")
    reordered = bscr.as_array(order=("life", "market"))
    # Corr(life, market) == 0.25 in the BSCR matrix.
    assert reordered[0, 1] == pytest.approx(0.25)


def test_missing_matrix_raises(params: ParameterPack) -> None:
    with pytest.raises(KeyError, match="not found"):
        params.correlation("does_not_exist")


def test_non_symmetric_matrix_rejected() -> None:
    with pytest.raises(ValueError, match="symmetric"):
        CorrelationMatrix(
            labels=("a", "b"),
            matrix=((1.0, 0.5), (0.2, 1.0)),
        )


def test_bad_diagonal_rejected() -> None:
    with pytest.raises(ValueError, match="diagonal"):
        CorrelationMatrix(
            labels=("a", "b"),
            matrix=((0.9, 0.0), (0.0, 1.0)),
        )
