"""Modules page: per-module and per-sub-module capital charges."""

from __future__ import annotations

import dash
from dash import html

dash.register_page(__name__, path="/modules", name="Modules")

layout = html.Div(
    [
        html.H2("Risk modules"),
        html.P(
            "A bar/waterfall chart of each module's capital charge and a "
            "drill-down to sub-modules will live here."
        ),
        # TODO: Plotly bar chart of ModuleResult.capital per module.
    ]
)
