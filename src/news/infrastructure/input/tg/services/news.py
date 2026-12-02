import logging

from telegram import Message
from telegram.constants import ParseMode

from news.domain.api.news_service import NewsService
from news.infrastructure.input.tg.utils.formatting import format_news_item

logger = logging.getLogger(__name__)


async def send_news_item(message: Message, text: str, news_service: NewsService) -> None:
    item = await news_service.handle_message(message.chat_id, text)
    if item is None:
        return

    logger.info(
        "News item sent",
        extra={"event": "news_sent", "chat_id": message.chat_id, "source": item.source},
    )
    await message.reply_text(format_news_item(item), parse_mode=ParseMode.HTML)
