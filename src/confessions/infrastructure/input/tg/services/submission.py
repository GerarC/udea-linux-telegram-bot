import logging

from telegram import Bot, Message, User
from telegram.constants import ParseMode
from telegram.error import TelegramError

from confessions.domain.api.confession_submission_service import ConfessionSubmissionService
from confessions.domain.api.confession_title_service import ConfessionTitleService
from confessions.infrastructure.input.tg.utils.formatting import format_confession
from confessions.infrastructure.input.tg.utils.texts import USAGE_TEXT

logger = logging.getLogger(__name__)


async def submit_confession(
    bot: Bot,
    message: Message,
    user: User,
    args: list[str],
    submission_service: ConfessionSubmissionService,
    title_service: ConfessionTitleService,
) -> None:
    if not args:
        await message.reply_text(USAGE_TEXT)
        return

    confession = await submission_service.submit_confession(
        message.chat_id, user.id, user.username or "", user.full_name, " ".join(args)
    )

    logger.info(
        "Confession submitted",
        extra={"event": "confession_submitted", "chat_id": message.chat_id, "confession_id": confession.id},
    )

    formatted = await format_confession(confession, title_service)
    await bot.send_message(message.chat_id, formatted, parse_mode=ParseMode.HTML)

    try:
        await message.delete()
    except TelegramError:
        # NOTE: deleting the /confesar message needs the bot to be a group admin with
        # delete rights - not fatal, but the confession stops being anonymous without it
        # since the original message still shows the author's name.
        logger.warning(
            "Could not delete /confesar command message",
            extra={"event": "confession_message_delete_failed", "chat_id": message.chat_id},
        )
