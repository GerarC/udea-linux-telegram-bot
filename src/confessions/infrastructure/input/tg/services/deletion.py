import logging

from telegram import Message, Update
from telegram.ext import ContextTypes

from common.infrastructure.input.tg.admin_check import requester_is_admin
from confessions.domain.api.confession_deletion_service import ConfessionDeletionService
from confessions.infrastructure.input.tg.utils.texts import ADMIN_ONLY_DELETE, DELETE_USAGE, INVALID_ID

logger = logging.getLogger(__name__)


async def delete_confession(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    message: Message,
    args: list[str],
    deletion_service: ConfessionDeletionService,
) -> None:
    if not args:
        await message.reply_text(DELETE_USAGE)
        return

    try:
        confession_id = int(args[0])
    except ValueError:
        await message.reply_text(INVALID_ID)
        return

    chat_id = message.chat_id

    is_admin = await requester_is_admin(update, context, message)
    if is_admin is None:
        return

    result = await deletion_service.delete_confession(chat_id, confession_id, is_admin)

    if result is None:
        await message.reply_text(ADMIN_ONLY_DELETE)
        return

    logger.info(
        "Confession deleted",
        extra={"event": "confession_deleted", "chat_id": chat_id, "confession_id": confession_id},
    )
    await message.reply_text(f"🗑️ Confesión #{confession_id} borrada.")
