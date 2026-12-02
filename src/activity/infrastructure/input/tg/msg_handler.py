from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from activity.domain.api.activity_service import ActivityService
from activity.domain.api.all_time_ranking_service import AllTimeRankingService
from activity.domain.api.group_stats_service import GroupStatsService
from activity.domain.api.monthly_ranking_service import MonthlyRankingService
from activity.infrastructure.input.tg.services.group_stats import send_group_stats
from activity.infrastructure.input.tg.services.message_tracking import register_message
from activity.infrastructure.input.tg.services.most_inactive import send_most_inactive
from common.application.bootstrap.container import ApplicationContainer


@inject
async def track_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    activity_service: ActivityService = Provide[ApplicationContainer.activity.usecase],
) -> None:
    message = update.effective_message
    user = update.effective_user
    if message is None or user is None:
        return

    await register_message(message, user, activity_service)


@inject
async def most_inactive_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    monthly_ranking_service: MonthlyRankingService = Provide[ApplicationContainer.activity.monthly_ranking_usecase],
    all_time_ranking_service: AllTimeRankingService = Provide[ApplicationContainer.activity.all_time_ranking_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_most_inactive(
        message,
        context.args or [],
        monthly_ranking_service,
        all_time_ranking_service,
    )


@inject
async def group_stats_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    group_stats_service: GroupStatsService = Provide[ApplicationContainer.activity.group_stats_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_group_stats(message, group_stats_service)
