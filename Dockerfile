# syntax=docker/dockerfile:1
# ---------------------------------------------------------------------------
# Multi-stage build for the Solvency II SCR Dash app, using uv.
# ---------------------------------------------------------------------------
ARG PYTHON_VERSION=3.12

# ---- builder: resolve & install dependencies into a venv ----
FROM ghcr.io/astral-sh/uv:python${PYTHON_VERSION}-bookworm-slim AS builder

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

WORKDIR /app

# Install dependencies first (cached layer), without the project source.
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project --no-dev --extra app

# Now install the project itself.
COPY . .
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --extra app

# ---- runtime: minimal image with just the venv and source ----
FROM python:${PYTHON_VERSION}-slim-bookworm AS runtime

# Run as a non-root user.
RUN groupadd --gid 1000 app && \
    useradd --uid 1000 --gid app --shell /bin/bash --create-home app

WORKDIR /app
COPY --from=builder --chown=app:app /app /app

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    SCR_APP_HOST=0.0.0.0 \
    SCR_APP_PORT=8050

USER app
EXPOSE 8050

# Serve the Dash app via gunicorn (the WSGI `server` object in app.py).
# gunicorn is pulled in transitively; if not, add it to the [app] extra.
CMD ["gunicorn", "--bind", "0.0.0.0:8050", "--workers", "2", "apps.dash_app.app:server"]
