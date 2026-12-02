import logging

from telegram import Message, Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from common.infrastructure.input.tg.admin_check import requester_is_admin
from common.infrastructure.input.tg.display_name import display_name
from points.domain.api.points_service import PointsService
from points.infrastructure.input.tg.utils.formatting import format_grant_result
from points.infrastructure.input.tg.utils.texts import ADMIN_ONLY, INVALID_AMOUNT, REPLY_REQUIRED, USAGE_TEXT

logger = logging.getLogger(__name__)


async def grant_points(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    message: Message,
    args: list[str],
    points_service: PointsService,
) -> None:
    if message.reply_to_message is None or message.reply_to_message.from_user is None:
        await message.reply_text(REPLY_REQUIRED)
        return

    if not args:
        await message.reply_text(USAGE_TEXT)
        return

    try:
        amount = int(args[0])
    except ValueError:
        await message.reply_text(INVALID_AMOUNT)
        return

    granter = update.effective_user
    target = message.reply_to_message.from_user
    chat_id = message.chat_id

    if granter is None:
        return

    granter_is_admin = await requester_is_admin(update, context, message)
    if granter_is_admin is None:
        return

    result = await points_service.grant_points(
        chat_id=chat_id,
        granter_is_admin=granter_is_admin,
        target_id=target.id,
        target_username=target.username or "",
        target_full_name=target.full_name,
        amount=amount,
    )

    if result is None:
        await message.reply_text(ADMIN_ONLY)
        return

    logger.info(
        "Points granted",
        extra={
            "event": "points_granted",
            "chat_id": chat_id,
            "granter_id": granter.id,
            "target_id": target.id,
            "amount": amount,
        },
    )

    text_body = format_grant_result(display_name(granter), display_name(target), amount, result)
    await message.reply_text(text_body, parse_mode=ParseMode.HTML)
