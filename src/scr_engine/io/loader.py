"""Build a validated :class:`PortfolioInput` from an input directory.

The mapping of logical table names to files (and Excel sheets) is described by
a manifest YAML, ``manifest.yaml``, placed in the input directory. This keeps
file naming flexible and the engine decoupled from any particular file layout.

Manifest format::

    valuation_date: 2025-12-31
    reporting_currency: EUR
    tables:
      equity_exposures: { file: market.xlsx, sheet: Equity }
      bond_exposures:   { file: market.xlsx, sheet: Bonds }
      life_policies:    { file: life.csv }
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any

import yaml
from loguru import logger

from scr_engine.io.readers import read_table
from scr_engine.models.inputs import PortfolioInput

_MANIFEST_NAME = "manifest.yaml"


def _read_manifest(input_dir: Path) -> dict[str, Any]:
    manifest_path = input_dir / _MANIFEST_NAME
    if not manifest_path.exists():
        msg = (
            f"No {_MANIFEST_NAME} found in {input_dir}. It must map logical "
            "table names to input files (see scr_engine.io.loader docstring)."
        )
        raise FileNotFoundError(msg)
    with manifest_path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    return data


def load_portfolio(
    input_dir: Path,
    *,
    valuation_date: dt.date | None = None,
    reporting_currency: str | None = None,
) -> PortfolioInput:
    """Load all input tables described by the manifest into a PortfolioInput.

    Args:
        input_dir: Directory containing ``manifest.yaml`` and the data files.
        valuation_date: Overrides the manifest's valuation date if provided.
        reporting_currency: Overrides the manifest's currency if provided.

    Returns:
        A validated :class:`PortfolioInput` with every manifest table loaded.

    Raises:
        FileNotFoundError: If the manifest or a referenced file is missing.
    """
    manifest = _read_manifest(input_dir)

    val_date = valuation_date or _parse_date(manifest.get("valuation_date"))
    currency = reporting_currency or str(manifest.get("reporting_currency", "EUR"))

    tables = {}
    for name, spec in (manifest.get("tables") or {}).items():
        spec = spec or {}
        file_name = spec.get("file")
        if not file_name:
            msg = f"Manifest table {name!r} is missing a 'file' entry."
            raise ValueError(msg)
        path = input_dir / file_name
        logger.debug("Loading table {} from {}", name, path.name)
        tables[name] = read_table(path, sheet=spec.get("sheet"))

    logger.info("Loaded {} input table(s) from {}", len(tables), input_dir)
    return PortfolioInput(
        valuation_date=val_date,
        reporting_currency=currency,
        tables=tables,
    )


def _parse_date(value: Any) -> dt.date:
    if isinstance(value, dt.date):
        return value
    if isinstance(value, str):
        return dt.date.fromisoformat(value)
    msg = f"Manifest 'valuation_date' must be an ISO date, got {value!r}."
    raise ValueError(msg)
