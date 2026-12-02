from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from points.domain.api.points_service import PointsService
from points.domain.api.ranking_service import RankingService
from points.domain.api.user_points_service import UserPointsService
from points.infrastructure.input.tg.services.grant import grant_points
from points.infrastructure.input.tg.services.my_points import send_my_points
from points.infrastructure.input.tg.services.ranking import send_ranking


@inject
async def grant_points_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    points_service: PointsService = Provide[ApplicationContainer.points.usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await grant_points(update, context, message, context.args or [], points_service)


@inject
async def ranking_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    ranking_service: RankingService = Provide[ApplicationContainer.points.ranking_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_ranking(message, ranking_service)


@inject
async def my_points_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    user_points_service: UserPointsService = Provide[ApplicationContainer.points.user_points_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_my_points(update, message, user_points_service)
