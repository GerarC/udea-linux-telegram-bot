import os
from dataclasses import dataclass

from charts.domain.utils.constants import DEFAULT_TIMEZONE, DEFAULT_TOP_LIMIT


@dataclass(frozen=True)
class ChartsSettings:
    timezone: str
    top_limit: int


def load_charts_settings() -> ChartsSettings:
    timezone = os.environ.get("CHARTS_TIMEZONE", DEFAULT_TIMEZONE)
    top_limit = int(os.environ.get("CHARTS_TOP_LIMIT", DEFAULT_TOP_LIMIT))
    return ChartsSettings(timezone=timezone, top_limit=top_limit)
