"""Marimo notebook: run the SCR engine and inspect the result.

Launch with:  uv run marimo edit notebooks/01_run_scr.py
"""

import marimo

__generated_with = "0.10.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    from scr_engine.config.settings import get_settings
    from scr_engine.runner import run_scr

    return get_settings, mo, run_scr


@app.cell
def _(mo):
    mo.md(
        """
        # Solvency II SCR — run & inspect

        This reactive notebook runs the engine end-to-end and lets you explore
        the module results. The module bodies are stubs, so `run_scr()` will
        raise `NotImplementedError` until you implement them.
        """
    )
    return


@app.cell
def _(get_settings):
    settings = get_settings()
    settings
    return (settings,)


@app.cell
def _(mo, run_scr, settings):
    # Uncomment once the modules are implemented:
    # result = run_scr(settings)
    # mo.ui.table(...)  # render result.module_results
    mo.md("> Implement the risk modules, then call `run_scr(settings)` here.")
    return


if __name__ == "__main__":
    app.run()
