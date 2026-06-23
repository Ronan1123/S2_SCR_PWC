"""Low-level readers: load a single tabular file into a Polars DataFrame.

Supported formats are inferred from the file extension:

* ``.csv`` / ``.tsv`` -- delimited text (Polars native).
* ``.xlsx`` / ``.xls`` -- Excel, read via Polars' calamine backend.
* ``.parquet`` -- columnar (Polars native).

A small :func:`sql_query` helper runs DuckDB SQL over one or more DataFrames
for cases where set-based logic is clearer than the Polars API.
"""

from __future__ import annotations

from pathlib import Path

import polars as pl

_CSV_SUFFIXES = {".csv", ".tsv", ".txt"}
_EXCEL_SUFFIXES = {".xlsx", ".xls", ".xlsm"}


def read_table(
    path: Path,
    *,
    sheet: str | None = None,
) -> pl.DataFrame:
    """Read a single tabular file into a Polars DataFrame.

    Args:
        path: Path to a ``.csv``/``.tsv``, ``.xlsx``/``.xls`` or ``.parquet`` file.
        sheet: Worksheet name for Excel files. Ignored for other formats.
            Defaults to the first sheet.

    Returns:
        The file contents as a Polars DataFrame.

    Raises:
        FileNotFoundError: If ``path`` does not exist.
        ValueError: If the file extension is not supported.
    """
    if not path.exists():
        msg = f"Input file not found: {path}"
        raise FileNotFoundError(msg)

    suffix = path.suffix.lower()
    if suffix in _CSV_SUFFIXES:
        separator = "\t" if suffix == ".tsv" else ","
        return pl.read_csv(path, separator=separator, infer_schema_length=10_000)
    if suffix in _EXCEL_SUFFIXES:
        # Polars uses the calamine engine (fastexcel) for Excel reading.
        return pl.read_excel(path, sheet_name=sheet)
    if suffix == ".parquet":
        return pl.read_parquet(path)

    msg = f"Unsupported input format {suffix!r} for {path.name}."
    raise ValueError(msg)


def sql_query(query: str, **tables: pl.DataFrame) -> pl.DataFrame:
    """Run a SQL query over one or more Polars DataFrames.

    Each keyword argument registers a DataFrame as a queryable relation under
    that name. Uses Polars' native SQL context — no PyArrow required.

    Args:
        query: A SQL statement referencing the registered table names.
        **tables: Named DataFrames to expose to the query.

    Returns:
        The query result as a Polars DataFrame.

    Example:
        >>> sql_query(
        ...     "SELECT rating, SUM(value) AS v FROM bonds GROUP BY rating",
        ...     bonds=my_frame,
        ... )  # doctest: +SKIP
    """
    ctx = pl.SQLContext(tables, eager=True)
    return ctx.execute(query)
