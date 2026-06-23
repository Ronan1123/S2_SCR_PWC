"""Dash application entry point.

A minimal multi-page skeleton wired to the SCR engine. Pages live in
``apps/dash_app/pages`` and are auto-registered via Dash's pages feature.

Run locally:

    uv run python -m apps.dash_app.app

or via Docker (see the repo Dockerfile / docker-compose.yml).
"""

from __future__ import annotations

import dash
import dash_bootstrap_components as dbc
from dash import Dash, html

from scr_engine.config.settings import get_settings
from scr_engine.logging import configure_logging


def create_app() -> Dash:
    """Create and configure the Dash application.

    Returns:
        The configured Dash app (with pages registered).
    """
    settings = get_settings()
    configure_logging(settings.log_level)

    app = Dash(
        __name__,
        use_pages=True,
        pages_folder="pages",
        external_stylesheets=[dbc.themes.BOOTSTRAP],
        title="Solvency II SCR",
    )

    navbar = dbc.NavbarSimple(
        brand="Solvency II SCR Model",
        color="dark",
        dark=True,
        children=[
            dbc.NavItem(dbc.NavLink("Overview", href="/")),
            dbc.NavItem(dbc.NavLink("Modules", href="/modules")),
            dbc.NavItem(dbc.NavLink("Aggregation", href="/aggregation")),
        ],
    )

    app.layout = dbc.Container(
        [navbar, html.Div(dash.page_container, className="mt-4")],
        fluid=True,
    )
    return app


app = create_app()
server = app.server  # WSGI entry point for gunicorn / production servers.


def main() -> None:
    """Run the development server."""
    settings = get_settings()
    app.run(host=settings.app_host, port=settings.app_port, debug=settings.app_debug)


if __name__ == "__main__":
    main()
