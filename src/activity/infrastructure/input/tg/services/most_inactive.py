import logging

from telegram import Message
from telegram.constants import ParseMode

from activity.domain.api.all_time_ranking_service import AllTimeRankingService
from activity.domain.api.monthly_ranking_service import MonthlyRankingService
from activity.infrastructure.input.tg.utils.formatting import format_all_time, format_monthly
from activity.infrastructure.input.tg.utils.texts import USAGE_TEXT

logger = logging.getLogger(__name__)


async def send_most_inactive(
    message: Message,
    args: list[str],
    monthly_ranking_service: MonthlyRankingService,
    all_time_ranking_service: AllTimeRankingService,
) -> None:
    scope = args[0].lower() if args else None
    if scope not in (None, "mes", "total"):
        await message.reply_text(USAGE_TEXT)
        return

    sections = []
    if scope in (None, "mes"):
        sections.append(format_monthly(await monthly_ranking_service.get_monthly_ranking(message.chat_id)))
    if scope in (None, "total"):
        sections.append(format_all_time(await all_time_ranking_service.get_all_time_ranking(message.chat_id)))

    logger.info(
        "Most inactive ranking viewed",
        extra={"event": "most_inactive_viewed", "chat_id": message.chat_id, "scope": scope},
    )
    await message.reply_text("\n\n".join(sections), parse_mode=ParseMode.HTML)
