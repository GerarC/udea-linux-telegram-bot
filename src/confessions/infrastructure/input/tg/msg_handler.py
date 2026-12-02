from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from confessions.domain.api.confession_deletion_service import ConfessionDeletionService
from confessions.domain.api.confession_listing_service import ConfessionListingService
from confessions.domain.api.confession_submission_service import ConfessionSubmissionService
from confessions.domain.api.confession_title_service import ConfessionTitleService
from confessions.infrastructure.input.tg.services.deletion import delete_confession
from confessions.infrastructure.input.tg.services.listing import send_confessions
from confessions.infrastructure.input.tg.services.submission import submit_confession


@inject
async def confesar_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    submission_service: ConfessionSubmissionService = Provide[
        ApplicationContainer.confessions.confession_submission_usecase
    ],
    title_service: ConfessionTitleService = Provide[ApplicationContainer.confessions.confession_title_usecase],
) -> None:
    message = update.effective_message
    user = update.effective_user
    if message is None or user is None:
        return

    await submit_confession(context.bot, message, user, context.args or [], submission_service, title_service)


@inject
async def confesiones_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    listing_service: ConfessionListingService = Provide[ApplicationContainer.confessions.confession_listing_usecase],
    title_service: ConfessionTitleService = Provide[ApplicationContainer.confessions.confession_title_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_confessions(message, listing_service, title_service)


@inject
async def borrar_confesion_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    deletion_service: ConfessionDeletionService = Provide[ApplicationContainer.confessions.confession_deletion_usecase],
) -> None:
    message = update.effective_message
    user = update.effective_user
    if message is None or user is None:
        return

    await delete_confession(update, context, message, context.args or [], deletion_service)
