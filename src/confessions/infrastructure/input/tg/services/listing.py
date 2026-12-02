import logging

from telegram import Message

from confessions.domain.api.confession_listing_service import ConfessionListingService
from confessions.domain.api.confession_title_service import ConfessionTitleService
from confessions.infrastructure.input.tg.utils.formatting import format_confession
from confessions.infrastructure.input.tg.utils.texts import NO_CONFESSIONS

logger = logging.getLogger(__name__)


async def send_confessions(
    message: Message,
    listing_service: ConfessionListingService,
    title_service: ConfessionTitleService,
) -> None:
    confessions = await listing_service.list_confessions(message.chat_id)
    if not confessions:
        await message.reply_text(NO_CONFESSIONS)
        return

    logger.info("Confessions listed", extra={"event": "confessions_listed", "chat_id": message.chat_id})

    formatted = [await format_confession(confession, title_service) for confession in confessions]
    await message.reply_html("\n\n".join(formatted))
