"""Orchestrate a full SCR run: load -> calculate modules -> aggregate -> save.

This is the single entry point used by the Dash app, the marimo notebooks and
the ``scr-run`` console script. The module bodies are stubs, so an end-to-end
run currently raises :class:`NotImplementedError` from the first unimplemented
sub-module -- the wiring around them is complete and tested.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from loguru import logger

from scr_engine.aggregation.engine import aggregate_scr
from scr_engine.config.params_loader import load_parameter_pack
from scr_engine.config.settings import Settings, get_settings
from scr_engine.io.loader import load_portfolio
from scr_engine.logging import configure_logging
from scr_engine.models.results import ModuleResult, SCRResult
from scr_engine.models.taxonomy import ModuleId
from scr_engine.modules import build_modules


def run_scr(settings: Settings | None = None) -> SCRResult:
    """Run the full SCR calculation for the given settings.

    Args:
        settings: Run settings. Defaults to :func:`get_settings`.

    Returns:
        The aggregated SCR result.
    """
    settings = settings or get_settings()
    configure_logging(settings.log_level)

    logger.info("Starting SCR run for {}", settings.valuation_date)
    params = load_parameter_pack(settings.config_dir)
    portfolio = load_portfolio(
        settings.input_dir,
        valuation_date=settings.valuation_date,
        reporting_currency=settings.reporting_currency,
    )

    modules = build_modules(params)
    module_results: list[ModuleResult] = []
    for module_id, module in modules.items():
        # Operational risk is computed by the aggregator (it needs the BSCR).
        if module_id is ModuleId.OPERATIONAL:
            continue
        logger.info("Calculating module: {}", module_id.value)
        module_results.append(module.calculate(portfolio))

    return aggregate_scr(
        module_results,
        portfolio,
        params,
        valuation_date=settings.valuation_date,
        reporting_currency=settings.reporting_currency,
    )


def save_result(result: SCRResult, output_dir: Path) -> Path:
    """Write the SCR result to a timestamped JSON file.

    Args:
        result: The result to persist.
        output_dir: Directory to write into (created if missing).

    Returns:
        The path of the written file.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / f"scr_result_{result.valuation_date.isoformat()}.json"
    out_path.write_text(
        json.dumps(result.model_dump(mode="json"), indent=2), encoding="utf-8"
    )
    logger.info("Wrote result to {}", out_path)
    return out_path


def main(argv: list[str] | None = None) -> int:
    """Console-script entry point for ``scr-run``.

    Args:
        argv: Optional argument list (defaults to ``sys.argv``).

    Returns:
        Process exit code (0 on success).
    """
    parser = argparse.ArgumentParser(description="Run the Solvency II SCR model.")
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Compute the SCR but do not write a result file.",
    )
    args = parser.parse_args(argv)

    settings = get_settings()
    result = run_scr(settings)
    if not args.no_save:
        save_result(result, settings.output_dir)
    logger.success("SCR = {:,.2f} {}", result.scr, result.reporting_currency)
    return 0


if __name__ == "__main__":
    sys.exit(main())
