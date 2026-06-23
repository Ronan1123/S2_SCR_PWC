"""The Solvency II standard-formula risk taxonomy as enumerations.

These identifiers are the single source of truth used throughout the engine to
key results, look up correlation matrices and label outputs. They follow the
structure of the Solvency II Delegated Regulation (EU) 2015/35.
"""

from __future__ import annotations

from enum import StrEnum


class ModuleId(StrEnum):
    """Top-level SCR risk modules that feed the Basic SCR (BSCR).

    Operational risk and the loss-absorbing capacity adjustments sit outside
    the BSCR correlation but are included here for a complete taxonomy.
    """

    MARKET = "market"
    COUNTERPARTY = "counterparty"
    LIFE = "life"
    HEALTH = "health"
    NON_LIFE = "non_life"
    INTANGIBLES = "intangibles"
    OPERATIONAL = "operational"


class SubModuleId(StrEnum):
    """Risk sub-modules within each top-level module."""

    # --- Market risk ---
    MKT_INTEREST_RATE = "mkt_interest_rate"
    MKT_EQUITY = "mkt_equity"
    MKT_PROPERTY = "mkt_property"
    MKT_SPREAD = "mkt_spread"
    MKT_CURRENCY = "mkt_currency"
    MKT_CONCENTRATION = "mkt_concentration"

    # --- Counterparty default risk ---
    CD_TYPE_1 = "cd_type_1"
    CD_TYPE_2 = "cd_type_2"

    # --- Life underwriting risk ---
    LIFE_MORTALITY = "life_mortality"
    LIFE_LONGEVITY = "life_longevity"
    LIFE_DISABILITY = "life_disability"
    LIFE_LAPSE = "life_lapse"
    LIFE_EXPENSE = "life_expense"
    LIFE_REVISION = "life_revision"
    LIFE_CATASTROPHE = "life_catastrophe"

    # --- Health underwriting risk ---
    HEALTH_SLT = "health_slt"
    HEALTH_NSLT = "health_nslt"
    HEALTH_CATASTROPHE = "health_catastrophe"

    # --- Non-life underwriting risk ---
    NL_PREMIUM_RESERVE = "nl_premium_reserve"
    NL_LAPSE = "nl_lapse"
    NL_CATASTROPHE = "nl_catastrophe"


# Mapping of each module to the sub-modules it aggregates.
MODULE_SUBMODULES: dict[ModuleId, tuple[SubModuleId, ...]] = {
    ModuleId.MARKET: (
        SubModuleId.MKT_INTEREST_RATE,
        SubModuleId.MKT_EQUITY,
        SubModuleId.MKT_PROPERTY,
        SubModuleId.MKT_SPREAD,
        SubModuleId.MKT_CURRENCY,
        SubModuleId.MKT_CONCENTRATION,
    ),
    ModuleId.COUNTERPARTY: (
        SubModuleId.CD_TYPE_1,
        SubModuleId.CD_TYPE_2,
    ),
    ModuleId.LIFE: (
        SubModuleId.LIFE_MORTALITY,
        SubModuleId.LIFE_LONGEVITY,
        SubModuleId.LIFE_DISABILITY,
        SubModuleId.LIFE_LAPSE,
        SubModuleId.LIFE_EXPENSE,
        SubModuleId.LIFE_REVISION,
        SubModuleId.LIFE_CATASTROPHE,
    ),
    ModuleId.HEALTH: (
        SubModuleId.HEALTH_SLT,
        SubModuleId.HEALTH_NSLT,
        SubModuleId.HEALTH_CATASTROPHE,
    ),
    ModuleId.NON_LIFE: (
        SubModuleId.NL_PREMIUM_RESERVE,
        SubModuleId.NL_LAPSE,
        SubModuleId.NL_CATASTROPHE,
    ),
    ModuleId.INTANGIBLES: (),
    ModuleId.OPERATIONAL: (),
}

# Modules that participate in the BSCR correlation matrix (operational risk and
# intangibles are added to the BSCR separately, not via the correlation).
BSCR_MODULES: tuple[ModuleId, ...] = (
    ModuleId.MARKET,
    ModuleId.COUNTERPARTY,
    ModuleId.LIFE,
    ModuleId.HEALTH,
    ModuleId.NON_LIFE,
)
