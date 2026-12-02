from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class HeatmapCell:
    """Messages sent on a weekday (0=Monday..6=Sunday) during an hour (0..23)."""

    weekday: int
    hour: int
    message_count: int


@dataclass(frozen=True)
class ActivityHeatmap:
    """A zero-filled 7x24 activity grid for a date window, ready to render."""

    start_date: date
    end_date: date
    cells: tuple[HeatmapCell, ...]
    active_days: int
    total_messages: int
    peak: HeatmapCell | None
