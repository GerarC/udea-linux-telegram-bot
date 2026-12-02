from typing import Any

from dependency_injector.wiring import Provide, inject
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from duels.domain.api.duel_resolution_service import DuelResolutionService
from duels.infrastructure.input.tg.services.resolve_duel import resolve_duel
from points.domain.api.points_award_service import PointsAwardService


@inject
async def resolve_duel_job(
    context: ContextTypes.DEFAULT_TYPE,
    resolution_service: DuelResolutionService = Provide[ApplicationContainer.duels.resolution_usecase],
    award_service: PointsAwardService = Provide[ApplicationContainer.points.award_usecase],
) -> None:
    if context.job is None:
        return

    # NOTE: Job.data is typed as plain `object` (arbitrary user data) by PTB - narrow
    # it to the dict shape start_duel/reschedule actually schedule it with.
    job_data: Any = context.job.data
    assert isinstance(job_data, dict)
    await resolve_duel(context, job_data, resolution_service, award_service)
