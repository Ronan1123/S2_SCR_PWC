"""Tests for the PortfolioInput container and readers."""

from __future__ import annotations

import datetime as dt

import polars as pl
import pytest

from scr_engine.io.readers import read_table, sql_query
from scr_engine.models.inputs import PortfolioInput


@pytest.fixture
def portfolio() -> PortfolioInput:
    return PortfolioInput(
        valuation_date=dt.date(2025, 12, 31),
        reporting_currency="EUR",
        tables={"bonds": pl.DataFrame({"value": [10.0, 20.0]})},
    )


def test_table_lookup(portfolio: PortfolioInput) -> None:
    assert portfolio.has("bonds")
    assert portfolio.table("bonds").height == 2


def test_missing_table_raises(portfolio: PortfolioInput) -> None:
    with pytest.raises(KeyError, match="not found"):
        portfolio.table("equities")


def test_read_csv(tmp_path) -> None:  # noqa: ANN001
    path = tmp_path / "data.csv"
    path.write_text("a,b\n1,2\n3,4\n", encoding="utf-8")
    frame = read_table(path)
    assert frame.columns == ["a", "b"]
    assert frame.height == 2


def test_read_unsupported_extension(tmp_path) -> None:  # noqa: ANN001
    path = tmp_path / "data.docx"
    path.write_text("nope", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported"):
        read_table(path)


def test_sql_query_over_polars() -> None:
    frame = pl.DataFrame({"rating": ["A", "A", "B"], "value": [1.0, 2.0, 3.0]})
    result = sql_query(
        "SELECT rating, SUM(value) AS total FROM bonds GROUP BY rating ORDER BY rating",
        bonds=frame,
    )
    assert result.to_dicts() == [
        {"rating": "A", "total": 3.0},
        {"rating": "B", "total": 3.0},
    ]
