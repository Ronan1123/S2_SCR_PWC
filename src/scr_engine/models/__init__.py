"""Typed domain models for the SCR engine (inputs, results and taxonomy)."""

from __future__ import annotations

from scr_engine.models.results import ModuleResult, SCRResult, SubResult
from scr_engine.models.taxonomy import ModuleId, SubModuleId

__all__ = [
    "ModuleId",
    "ModuleResult",
    "SCRResult",
    "SubModuleId",
    "SubResult",
]
