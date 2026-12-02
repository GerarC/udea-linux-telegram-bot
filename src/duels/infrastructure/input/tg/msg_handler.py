from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from duels.domain.api.duel_parser_service import DuelParserService
from duels.domain.api.duel_preparation_service import DuelPreparationService
from duels.domain.api.duel_registration_service import DuelRegistrationService
from duels.infrastructure.input.tg.services.start_duel import start_duel


@inject
async def duel_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    parser_service: DuelParserService = Provide[ApplicationContainer.duels.parser_usecase],
    preparation_service: DuelPreparationService = Provide[ApplicationContainer.duels.preparation_usecase],
    registration_service: DuelRegistrationService = Provide[ApplicationContainer.duels.registration_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await start_duel(
        context,
        message,
        context.args or [],
        parser_service,
        preparation_service,
        registration_service,
    )
