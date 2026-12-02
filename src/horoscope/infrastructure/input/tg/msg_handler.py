from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from horoscope.domain.api.horoscope_service import HoroscopeService
from horoscope.infrastructure.input.tg.services.horoscope import send_horoscope


@inject
async def horoscopo_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    horoscope_service: HoroscopeService = Provide[ApplicationContainer.horoscope.horoscope_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_horoscope(message, context.args or [], horoscope_service)
