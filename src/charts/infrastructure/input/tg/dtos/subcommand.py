from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from telegram import Message

from charts.domain.api.activity_heatmap_service import ActivityHeatmapService
from charts.domain.api.top_service import TopService
from charts.domain.model.activity_heatmap import ActivityHeatmap
from charts.domain.model.top_ranking import TopRanking
from charts.domain.spi.chart_renderer_port import ChartRendererPort


@dataclass(frozen=True)
class SubcommandContext:
    """Dependencies a /grafica subcommand may need, resolved once per command."""

    message: Message
    heatmap_service: ActivityHeatmapService
    heatmap_renderer: ChartRendererPort[ActivityHeatmap]
    top_service: TopService
    top_renderer: ChartRendererPort[TopRanking]


type SubcommandHandler = Callable[[SubcommandContext, list[str]], Awaitable[None]]
