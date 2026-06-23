"""Aggregation: combine module results into the BSCR and final SCR."""

from __future__ import annotations

from scr_engine.aggregation.engine import aggregate_scr, compute_bscr

__all__ = ["aggregate_scr", "compute_bscr"]
