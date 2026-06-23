"""Overview page: run summary and headline SCR figure."""

from __future__ import annotations

import dash
from dash import html

dash.register_page(__name__, path="/", name="Overview")

layout = html.Div(
    [
        html.H2("Overview"),
        html.P(
            "Headline SCR, BSCR and the diversification benefit for the latest "
            "run will be shown here. Wire this to scr_engine.runner.run_scr "
            "and render the result with Plotly."
        ),
        # TODO: load the latest SCRResult and display BSCR, Op, Adj and SCR.
    ]
)
