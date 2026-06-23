"""Validated input container passed to the risk modules.

The IO layer (:mod:`scr_engine.io`) is responsible for reading the raw
Excel/CSV files and constructing a :class:`PortfolioInput`. Each risk module
reads only the tables it needs via :meth:`PortfolioInput.table`.

Tables are held as Polars DataFrames: columnar, fast and zero-copy into
numpy/duckdb. The container itself is a thin, validated wrapper so that
modules receive a typed object rather than a bare dict.
"""

from __future__ import annotations

import datetime as dt

import polars as pl
from pydantic import BaseModel, ConfigDict, Field


class PortfolioInput(BaseModel):
    """All input tables for a single SCR run, keyed by logical table name.

    Attributes:
        valuation_date: Reporting date the inputs correspond to.
        reporting_currency: ISO 4217 code the figures are expressed in.
        tables: Mapping of logical table name (e.g. ``"equity_exposures"``)
            to a Polars DataFrame.
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, frozen=True)

    valuation_date: dt.date
    reporting_currency: str = Field(min_length=3, max_length=3)
    tables: dict[str, pl.DataFrame] = Field(default_factory=dict)

    def has(self, name: str) -> bool:
        """Return ``True`` if a table with ``name`` is present and non-empty."""
        table = self.tables.get(name)
        return table is not None and table.height > 0

    def table(self, name: str) -> pl.DataFrame:
        """Return the named table or raise a clear error if it is missing.

        Args:
            name: Logical table name.

        Returns:
            The requested Polars DataFrame.

        Raises:
            KeyError: If the table is not present in the input set.
        """
        try:
            return self.tables[name]
        except KeyError as exc:
            available = ", ".join(sorted(self.tables)) or "<none>"
            msg = f"Required input table {name!r} not found. Available: {available}."
            raise KeyError(msg) from exc
