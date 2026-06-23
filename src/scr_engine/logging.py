"""Centralised logging configuration using loguru.

Call :func:`configure_logging` once at process start (the runner and the Dash
app both do this). Modules elsewhere simply ``from loguru import logger``.
"""

from __future__ import annotations

import sys

from loguru import logger

_CONFIGURED = False

_FORMAT = (
    "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
    "<level>{level: <8}</level> | "
    "<cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>"
)


def configure_logging(level: str = "INFO") -> None:
    """Configure the global loguru logger.

    Idempotent: safe to call multiple times (e.g. from both the app and the
    runner). Only the first call takes effect.

    Args:
        level: Minimum log level (``TRACE`` .. ``ERROR``).
    """
    global _CONFIGURED
    if _CONFIGURED:
        return
    logger.remove()
    logger.add(sys.stderr, level=level.upper(), format=_FORMAT, enqueue=True)
    _CONFIGURED = True
