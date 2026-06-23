"""Aggregation page: BSCR build-up and diversification."""

from __future__ import annotations

import dash
from dash import html

dash.register_page(__name__, path="/aggregation", name="Aggregation")

layout = html.Div(
    [
        html.H2("Aggregation"),
        html.P(
            "Show the BSCR correlation aggregation, the diversification "
            "benefit, operational risk and the final SCR as a waterfall."
        ),
        # TODO: Plotly waterfall from modules -> BSCR -> +Op -> +Adj -> SCR.
    ]
)
