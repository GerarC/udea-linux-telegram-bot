from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from polls.domain.api.poll_parser_service import PollParserService
from polls.domain.api.poll_recorder_service import PollRecorderService
from polls.infrastructure.input.tg.services.create_poll import create_poll


@inject
async def encuesta_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    poll_parser_service: PollParserService = Provide[ApplicationContainer.polls.parser_usecase],
    poll_recorder_service: PollRecorderService = Provide[ApplicationContainer.polls.recorder_usecase],
) -> None:
    message = update.effective_message
    user = update.effective_user
    if message is None or user is None or not message.text:
        return

    await create_poll(context, message, user, message.text, poll_parser_service, poll_recorder_service)
