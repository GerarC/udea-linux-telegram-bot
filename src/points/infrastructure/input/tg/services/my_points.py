import logging

from telegram import Message, Update
from telegram.constants import ParseMode

from common.infrastructure.input.tg.display_name import display_name
from points.domain.api.user_points_service import UserPointsService
from points.infrastructure.input.tg.utils.formatting import format_user_points

logger = logging.getLogger(__name__)


async def send_my_points(update: Update, message: Message, user_points_service: UserPointsService) -> None:
    target = message.reply_to_message.from_user if message.reply_to_message else update.effective_user
    if target is None:
        return

    entry = await user_points_service.get_points(
        chat_id=message.chat_id,
        user_id=target.id,
        username=target.username or "",
        full_name=target.full_name,
    )
    logger.info("Points viewed", extra={"event": "points_viewed", "chat_id": message.chat_id, "target_id": target.id})
    await message.reply_text(format_user_points(display_name(target), entry), parse_mode=ParseMode.HTML)
