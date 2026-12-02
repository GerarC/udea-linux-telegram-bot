import logging

from telegram import Message, User
from telegram.ext import ContextTypes

from reminders.domain.api.reminder_parser_service import ReminderParserService
from reminders.domain.api.reminder_service import ReminderService
from reminders.domain.utils.constants import USAGE_EXAMPLE
from reminders.infrastructure.input.tg.job_handler import fire_reminder_job
from reminders.infrastructure.input.tg.utils.formatting import format_reminder_confirmation

logger = logging.getLogger(__name__)


async def schedule_reminder(
    context: ContextTypes.DEFAULT_TYPE,
    message: Message,
    user: User,
    args: list[str],
    reminder_parser_service: ReminderParserService,
    reminder_service: ReminderService,
) -> None:
    if not args:
        await message.reply_text(USAGE_EXAMPLE)
        return

    parsed = reminder_parser_service.parse(" ".join(args))

    if context.job_queue is None:
        return

    reminder = await reminder_service.schedule_reminder(
        message.chat_id, user.id, user.username or "", user.full_name, parsed
    )

    context.job_queue.run_once(
        fire_reminder_job,
        when=parsed.minutes * 60,
        data={"reminder_id": reminder.id},
        name=f"reminder:{reminder.id}",
    )

    logger.info(
        "Reminder scheduled",
        extra={
            "event": "reminder_scheduled",
            "chat_id": message.chat_id,
            "user_id": user.id,
            "reminder_id": reminder.id,
            "minutes": parsed.minutes,
        },
    )

    await message.reply_text(format_reminder_confirmation(reminder.remind_at))
