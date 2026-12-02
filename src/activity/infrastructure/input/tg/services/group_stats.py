import logging

from telegram import Message
from telegram.constants import ParseMode

from activity.domain.api.group_stats_service import GroupStatsService
from activity.infrastructure.input.tg.utils.formatting import format_group_stats
from activity.infrastructure.input.tg.utils.texts import NO_MESSAGES

logger = logging.getLogger(__name__)


async def send_group_stats(message: Message, group_stats_service: GroupStatsService) -> None:
    stats = await group_stats_service.get_group_stats(message.chat_id)
    if stats.messages_all_time == 0:
        await message.reply_text(NO_MESSAGES)
        return

    logger.info("Group stats viewed", extra={"event": "group_stats_viewed", "chat_id": message.chat_id})
    await message.reply_text(format_group_stats(stats), parse_mode=ParseMode.HTML)
