import logging

from telegram import Message, Update
from telegram.ext import ContextTypes

from banter.domain.api.add_compliment_service import AddComplimentService
from banter.domain.api.add_insult_service import AddInsultService
from banter.infrastructure.input.tg.utils.texts import (
    ADD_COMPLIMENT_USAGE,
    ADD_INSULT_USAGE,
    ADMIN_ONLY_COMPLIMENT,
    ADMIN_ONLY_INSULT,
    COMPLIMENT_ADDED,
    INSULT_ADDED,
)
from common.infrastructure.input.tg.admin_check import requester_is_admin

logger = logging.getLogger(__name__)


async def add_insult(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    message: Message,
    args: list[str],
    add_insult_service: AddInsultService,
) -> None:
    if not args:
        await message.reply_text(ADD_INSULT_USAGE)
        return

    is_admin = await requester_is_admin(update, context, message)
    if is_admin is None:
        return

    added = await add_insult_service.add(message.chat_id, is_admin, " ".join(args))
    if not added:
        await message.reply_text(ADMIN_ONLY_INSULT)
        return

    logger.info("Insult added", extra={"event": "insult_added", "chat_id": message.chat_id})
    await message.reply_text(INSULT_ADDED)


async def add_compliment(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    message: Message,
    args: list[str],
    add_compliment_service: AddComplimentService,
) -> None:
    if not args:
        await message.reply_text(ADD_COMPLIMENT_USAGE)
        return

    is_admin = await requester_is_admin(update, context, message)
    if is_admin is None:
        return

    added = await add_compliment_service.add(message.chat_id, is_admin, " ".join(args))
    if not added:
        await message.reply_text(ADMIN_ONLY_COMPLIMENT)
        return

    logger.info("Compliment added", extra={"event": "compliment_added", "chat_id": message.chat_id})
    await message.reply_text(COMPLIMENT_ADDED)
