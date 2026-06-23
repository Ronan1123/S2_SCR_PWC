"""Application settings, loaded from environment variables and ``.env``.

Settings are intentionally lightweight: directories, the valuation date, the
reporting currency and logging. Regulatory *parameters* (shocks, correlation
matrices) live in versioned YAML under ``config/params`` and are loaded by
:mod:`scr_engine.config.params_loader`, not here.
"""

from __future__ import annotations

import datetime as dt
from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Repository root, resolved relative to this file (src/scr_engine/config/).
_REPO_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    """Runtime settings for an SCR run.

    All values can be overridden via environment variables prefixed with
    ``SCR_`` (see ``.env.example``).
    """

    model_config = SettingsConfigDict(
        env_prefix="SCR_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    valuation_date: dt.date = Field(
        default=dt.date(2025, 12, 31),
        description="Reporting / valuation date for the SCR run.",
    )
    reporting_currency: str = Field(
        default="EUR",
        description="ISO 4217 reporting currency code.",
        min_length=3,
        max_length=3,
    )

    input_dir: Path = Field(default=_REPO_ROOT / "data" / "input")
    output_dir: Path = Field(default=_REPO_ROOT / "data" / "output")
    config_dir: Path = Field(
        default=_REPO_ROOT / "src" / "scr_engine" / "config" / "params"
    )

    log_level: str = Field(default="INFO", description="Loguru log level.")

    app_host: str = Field(default="127.0.0.1")
    app_port: int = Field(default=8050, ge=1, le=65535)
    app_debug: bool = Field(default=False)

    def resolved(self) -> "Settings":
        """Return a copy with all directory paths resolved to absolute paths."""
        return self.model_copy(
            update={
                "input_dir": self.input_dir.resolve(),
                "output_dir": self.output_dir.resolve(),
                "config_dir": self.config_dir.resolve(),
            }
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached, resolved settings instance for this process."""
    return Settings().resolved()
