from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from reminders.domain.api.reminder_parser_service import ReminderParserService
from reminders.domain.api.reminder_service import ReminderService
from reminders.infrastructure.input.tg.services.schedule_reminder import schedule_reminder


@inject
async def recordar_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    reminder_parser_service: ReminderParserService = Provide[ApplicationContainer.reminders.reminder_parser_usecase],
    reminder_service: ReminderService = Provide[ApplicationContainer.reminders.reminder_usecase],
) -> None:
    message = update.effective_message
    user = update.effective_user
    if message is None or user is None:
        return

    await schedule_reminder(context, message, user, context.args or [], reminder_parser_service, reminder_service)
