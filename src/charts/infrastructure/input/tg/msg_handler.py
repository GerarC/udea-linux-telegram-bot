from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from charts.domain.api.activity_heatmap_service import ActivityHeatmapService
from charts.domain.api.monthly_activity_service import MonthlyActivityService
from charts.domain.api.top_service import TopService
from charts.domain.model.activity_heatmap import ActivityHeatmap
from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.model.top_ranking import TopRanking
from charts.domain.spi.chart_renderer_port import ChartRendererPort
from charts.infrastructure.input.tg.dtos.subcommand import SubcommandContext
from charts.infrastructure.input.tg.services.monthly_activity import send_monthly_activity_chart
from charts.infrastructure.input.tg.services.registry import SUBCOMMANDS
from charts.infrastructure.input.tg.utils.texts import USAGE_TEXT
from common.application.bootstrap.container import ApplicationContainer


@inject
async def grafica_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    heatmap_service: ActivityHeatmapService = Provide[ApplicationContainer.charts.heatmap_usecase],
    top_service: TopService = Provide[ApplicationContainer.charts.top_usecase],
    heatmap_renderer: ChartRendererPort[ActivityHeatmap] = Provide[ApplicationContainer.charts.heatmap_renderer],
    top_renderer: ChartRendererPort[TopRanking] = Provide[ApplicationContainer.charts.top_ranking_renderer],
) -> None:
    message = update.effective_message
    if message is None:
        return

    args = context.args or []
    handler = SUBCOMMANDS.get(args[0].lower()) if args else None
    if handler is None:
        await message.reply_text(USAGE_TEXT)
        return

    subcommand_context = SubcommandContext(
        message=message,
        heatmap_service=heatmap_service,
        heatmap_renderer=heatmap_renderer,
        top_service=top_service,
        top_renderer=top_renderer,
    )
    await handler(subcommand_context, args[1:])


@inject
async def monthly_activity_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    monthly_activity_service: MonthlyActivityService = Provide[ApplicationContainer.charts.monthly_activity_usecase],
    renderer: ChartRendererPort[list[MonthlyActivity]] = Provide[ApplicationContainer.charts.monthly_activity_renderer],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_monthly_activity_chart(message, monthly_activity_service, renderer)
