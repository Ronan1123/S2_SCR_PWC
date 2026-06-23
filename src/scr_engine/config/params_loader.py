"""Load the versioned regulatory parameter pack from YAML.

The parameter pack contains the named correlation matrices and the scalar
shock/factor parameters used across modules. Keeping these in YAML (rather
than hard-coded) makes regulatory updates auditable via version control.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator


class CorrelationMatrix(BaseModel):
    """A labelled, symmetric correlation matrix.

    Attributes:
        labels: Ordered row/column labels (taxonomy ids as strings).
        matrix: Square correlation matrix aligned to ``labels``.
    """

    model_config = ConfigDict(frozen=True)

    labels: tuple[str, ...]
    matrix: tuple[tuple[float, ...], ...]

    @model_validator(mode="after")
    def _check_square_and_symmetric(self) -> "CorrelationMatrix":
        n = len(self.labels)
        if len(self.matrix) != n or any(len(row) != n for row in self.matrix):
            msg = f"Correlation matrix must be {n}x{n} to match its labels."
            raise ValueError(msg)
        arr = np.array(self.matrix, dtype=float)
        if not np.allclose(arr, arr.T, atol=1e-9):
            raise ValueError("Correlation matrix must be symmetric.")
        if not np.allclose(np.diag(arr), 1.0, atol=1e-9):
            raise ValueError("Correlation matrix diagonal must be 1.0.")
        return self

    def as_array(self, order: tuple[str, ...] | None = None) -> npt.NDArray[np.float64]:
        """Return the matrix as a numpy array, optionally reordered.

        Args:
            order: Desired label order. Must be a subset of :attr:`labels`.
                If ``None``, the native label order is used.

        Returns:
            The (reordered) correlation matrix as a float64 array.
        """
        base = np.array(self.matrix, dtype=np.float64)
        if order is None:
            return base
        idx = [self.labels.index(label) for label in order]
        return base[np.ix_(idx, idx)]


class ParameterPack(BaseModel):
    """All regulatory parameters for a run: correlations plus scalar params."""

    model_config = ConfigDict(frozen=True)

    correlations: dict[str, CorrelationMatrix] = Field(default_factory=dict)
    params: dict[str, Any] = Field(default_factory=dict)

    def correlation(self, name: str) -> CorrelationMatrix:
        """Return the named correlation matrix.

        Args:
            name: Matrix name (e.g. ``"bscr"`` or ``"market"``).

        Raises:
            KeyError: If no matrix with that name was loaded.
        """
        try:
            return self.correlations[name]
        except KeyError as exc:
            available = ", ".join(sorted(self.correlations)) or "<none>"
            msg = f"Correlation matrix {name!r} not found. Available: {available}."
            raise KeyError(msg) from exc


def _load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    return data or {}


def load_parameter_pack(config_dir: Path) -> ParameterPack:
    """Load the parameter pack from ``correlations.yaml`` and ``shocks.yaml``.

    Args:
        config_dir: Directory holding the YAML parameter files.

    Returns:
        A validated :class:`ParameterPack`.
    """
    corr_raw = _load_yaml(config_dir / "correlations.yaml")
    correlations = {
        name: CorrelationMatrix(
            labels=tuple(spec["labels"]),
            matrix=tuple(tuple(float(x) for x in row) for row in spec["matrix"]),
        )
        for name, spec in corr_raw.items()
    }
    params = _load_yaml(config_dir / "shocks.yaml")
    return ParameterPack(correlations=correlations, params=params)
