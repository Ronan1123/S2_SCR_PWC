"""The abstract interface every SCR risk module implements.

A risk module is a small, self-contained calculator. It receives the validated
:class:`~scr_engine.models.inputs.PortfolioInput` plus the loaded regulatory
parameter pack, and returns a :class:`~scr_engine.models.results.ModuleResult`.

Adding a new module is mechanical: subclass :class:`RiskModule`, set
``module_id``, implement :meth:`calculate`, and register it in
:mod:`scr_engine.modules`. This regular shape is deliberate -- it makes the
codebase predictable for both reviewers and GitHub Copilot.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from scr_engine.models.results import ModuleResult
from scr_engine.models.taxonomy import ModuleId

if TYPE_CHECKING:
    from scr_engine.config.params_loader import ParameterPack
    from scr_engine.models.inputs import PortfolioInput


class RiskModule(ABC):
    """Base class for a Solvency II standard-formula risk module.

    Subclasses must set :attr:`module_id` and implement :meth:`calculate`.
    """

    #: The taxonomy id this module computes. Set by every subclass.
    module_id: ModuleId

    def __init__(self, params: "ParameterPack") -> None:
        """Store the regulatory parameter pack for use during calculation.

        Args:
            params: Loaded shocks, factors and correlation matrices.
        """
        self.params = params

    @abstractmethod
    def calculate(self, inputs: "PortfolioInput") -> ModuleResult:
        """Compute the capital requirement for this module.

        Args:
            inputs: Validated portfolio input tables for the run.

        Returns:
            The module's capital charge and its sub-module breakdown.

        Raises:
            NotImplementedError: In stub modules that are not yet implemented.
        """
        raise NotImplementedError

    def __repr__(self) -> str:
        """Return a concise developer representation."""
        return f"{type(self).__name__}(module_id={self.module_id!r})"
