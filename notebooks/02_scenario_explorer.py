"""Marimo notebook: interactive correlation / scenario exploration.

Launch with:  uv run marimo edit notebooks/02_scenario_explorer.py
"""

import marimo

__generated_with = "0.10.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np

    from scr_engine.config.params_loader import load_parameter_pack
    from scr_engine.config.settings import get_settings
    from scr_engine.maths import correlation_aggregate, net_of_diversification

    return (
        correlation_aggregate,
        get_settings,
        load_parameter_pack,
        mo,
        net_of_diversification,
        np,
    )


@app.cell
def _(mo):
    mo.md(
        """
        # Scenario explorer

        Adjust hypothetical module charges and watch the BSCR aggregation and
        diversification benefit update reactively.
        """
    )
    return


@app.cell
def _(get_settings, load_parameter_pack):
    params = load_parameter_pack(get_settings().config_dir)
    bscr_corr = params.correlation("bscr")
    bscr_corr
    return bscr_corr, params


@app.cell
def _(mo):
    market = mo.ui.slider(0, 1000, value=300, label="Market")
    counterparty = mo.ui.slider(0, 1000, value=80, label="Counterparty")
    life = mo.ui.slider(0, 1000, value=200, label="Life")
    health = mo.ui.slider(0, 1000, value=50, label="Health")
    non_life = mo.ui.slider(0, 1000, value=150, label="Non-life")
    mo.vstack([market, counterparty, life, health, non_life])
    return counterparty, health, life, market, non_life


@app.cell
def _(
    bscr_corr,
    correlation_aggregate,
    counterparty,
    health,
    life,
    market,
    mo,
    net_of_diversification,
    non_life,
    np,
):
    charges = np.array(
        [market.value, counterparty.value, life.value, health.value, non_life.value],
        dtype=float,
    )
    corr = bscr_corr.as_array()
    bscr = correlation_aggregate(charges, corr)
    benefit = net_of_diversification(charges, corr)
    mo.md(f"**BSCR** = {bscr:,.1f} | **Diversification benefit** = {benefit:,.1f}")
    return benefit, bscr, charges, corr


if __name__ == "__main__":
    app.run()
