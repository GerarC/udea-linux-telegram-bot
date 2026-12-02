import logging

from telegram import Message
from telegram.constants import ParseMode

from points.domain.api.ranking_service import RankingService
from points.infrastructure.input.tg.utils.formatting import format_ranking
from points.infrastructure.input.tg.utils.texts import NO_RANKING

logger = logging.getLogger(__name__)


async def send_ranking(message: Message, ranking_service: RankingService) -> None:
    ranking = await ranking_service.get_ranking(message.chat_id)
    if not ranking:
        await message.reply_text(NO_RANKING)
        return

    logger.info("Ranking viewed", extra={"event": "ranking_viewed", "chat_id": message.chat_id})
    await message.reply_text(format_ranking(ranking), parse_mode=ParseMode.HTML)
