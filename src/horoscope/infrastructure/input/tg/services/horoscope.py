import logging

from telegram import Message

from horoscope.domain.api.horoscope_service import HoroscopeService
from horoscope.infrastructure.input.tg.utils.formatting import format_horoscope
from horoscope.infrastructure.input.tg.utils.texts import USAGE_TEXT

logger = logging.getLogger(__name__)


async def send_horoscope(message: Message, args: list[str], horoscope_service: HoroscopeService) -> None:
    if not args:
        await message.reply_text(USAGE_TEXT)
        return

    reading = await horoscope_service.get_horoscope(args[0])
    logger.info(
        "Horoscope viewed",
        extra={"event": "horoscope_viewed", "chat_id": message.chat_id, "sign": reading.sign},
    )
    await message.reply_html(format_horoscope(reading))
