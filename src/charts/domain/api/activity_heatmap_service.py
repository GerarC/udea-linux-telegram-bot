from typing import Protocol

from charts.domain.model.activity_heatmap import ActivityHeatmap


class ActivityHeatmapService(Protocol):
    """Inbound port: messages by weekday and hour for the recent activity window."""

    async def get_heatmap(self, chat_id: int) -> ActivityHeatmap:
        """Returns a zero-filled 7x24 grid for the last HEATMAP_WINDOW_DAYS days."""
        ...
