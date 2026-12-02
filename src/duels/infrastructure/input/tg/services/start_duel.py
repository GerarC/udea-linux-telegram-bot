import logging
from datetime import UTC, datetime

from telegram import Message
from telegram.constants import ParseMode
from telegram.error import TelegramError
from telegram.ext import ContextTypes

from duels.domain.api.duel_parser_service import DuelParserService
from duels.domain.api.duel_preparation_service import DuelPreparationService
from duels.domain.api.duel_registration_service import DuelRegistrationService
from duels.domain.model.duel import Duel
from duels.infrastructure.input.tg.job_handler import resolve_duel_job
from duels.infrastructure.input.tg.utils.formatting import (
    format_duel_question,
    format_duel_started,
)
from duels.infrastructure.input.tg.utils.texts import DUEL_ALREADY_ACTIVE, DUEL_UNAVAILABLE

logger = logging.getLogger(__name__)


async def start_duel(
    context: ContextTypes.DEFAULT_TYPE,
    message: Message,
    args: list[str],
    parser_service: DuelParserService,
    preparation_service: DuelPreparationService,
    registration_service: DuelRegistrationService,
) -> None:
    if context.job_queue is None:
        logger.error(
            "JobQueue is not available, cannot start a duel",
            extra={"event": "duel_job_queue_missing", "chat_id": message.chat_id},
        )
        await message.reply_text(DUEL_UNAVAILABLE)
        return

    parsed = parser_service.parse_duel(args)
    prepared = await preparation_service.prepare_duel(message.chat_id, parsed)

    poll_message = await context.bot.send_poll(
        chat_id=message.chat_id,
        question=format_duel_question(prepared),
        options=[f"@{prepared.player_a.username}", f"@{prepared.player_b.username}"],
        is_anonymous=False,
        allows_multiple_answers=False,
    )

    duel = await registration_service.register_duel(message.chat_id, poll_message.message_id, prepared)
    if duel is None:
        await _delete_message(context, message.chat_id, poll_message.message_id)
        await message.reply_text(DUEL_ALREADY_ACTIVE)
        return

    delay_seconds = max((duel.ends_at - datetime.now(UTC)).total_seconds(), 0)
    context.job_queue.run_once(
        resolve_duel_job,
        when=delay_seconds,
        data={"duel_id": duel.id, "chat_id": duel.chat_id, "message_id": duel.message_id},
        name=f"duel:{duel.id}",
    )

    logger.info(
        "Duel started",
        extra={
            "event": "duel_started",
            "chat_id": duel.chat_id,
            "duel_id": duel.id,
            "points": duel.points,
            "minutes": prepared.minutes,
        },
    )

    await _send_confirmation(context, message.chat_id, duel, prepared.minutes)
    await _delete_message(context, message.chat_id, message.message_id)


async def _send_confirmation(context: ContextTypes.DEFAULT_TYPE, chat_id: int, duel: Duel, minutes: int) -> None:
    # NOTE: the duel is already registered and the closing job is scheduled, so a
    # failed confirmation must not abort the command.
    try:
        await context.bot.send_message(
            chat_id=chat_id,
            text=format_duel_started(duel, minutes),
            parse_mode=ParseMode.HTML,
        )
    except TelegramError:
        logger.warning(
            "Could not send duel confirmation",
            extra={"event": "duel_confirmation_failed", "chat_id": chat_id},
        )


async def _delete_message(context: ContextTypes.DEFAULT_TYPE, chat_id: int, message_id: int) -> None:
    # NOTE: deleting the command needs the bot to be a group admin with delete
    # rights - not fatal, the duel itself is already running.
    try:
        await context.bot.delete_message(chat_id=chat_id, message_id=message_id)
    except TelegramError:
        logger.warning(
            "Could not delete duel command message",
            extra={"event": "duel_message_delete_failed", "chat_id": chat_id},
        )
