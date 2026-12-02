import logging

from telegram import Message, User
from telegram.error import TelegramError
from telegram.ext import ContextTypes

from polls.domain.api.poll_parser_service import PollParserService
from polls.domain.api.poll_recorder_service import PollRecorderService
from polls.infrastructure.input.tg.utils.texts import USAGE_TEXT

logger = logging.getLogger(__name__)


async def create_poll(
    context: ContextTypes.DEFAULT_TYPE,
    message: Message,
    user: User,
    text: str,
    poll_parser_service: PollParserService,
    poll_recorder_service: PollRecorderService,
) -> None:
    _, _, raw = text.partition(" ")
    if not raw.strip():
        await message.reply_text(USAGE_TEXT)
        return

    poll = poll_parser_service.parse_poll(raw)
    await context.bot.send_poll(
        chat_id=message.chat_id,
        question=poll.question,
        options=poll.options,
        is_anonymous=False,
        allows_multiple_answers=False,
    )
    await poll_recorder_service.record_poll(
        message.chat_id, user.id, user.username or "", user.full_name, poll.question
    )
    logger.info(
        "Poll created",
        extra={
            "event": "poll_created",
            "chat_id": message.chat_id,
            "user_id": user.id,
            "option_count": len(poll.options),
        },
    )

    try:
        await message.delete()
    except TelegramError:
        # NOTE: deleting another user's message needs the bot to be a group admin
        # with delete rights - not fatal, the poll itself was already created fine.
        logger.warning(
            "Could not delete /encuesta command message",
            extra={"event": "poll_message_delete_failed", "chat_id": message.chat_id},
        )
