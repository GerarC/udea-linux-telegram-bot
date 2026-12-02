import html
import logging

from telegram import Message

from banter.domain.api.compliment_service import ComplimentService
from banter.domain.api.target_resolver_service import TargetResolverService
from banter.infrastructure.input.tg.services.target import resolve_target
from banter.infrastructure.input.tg.utils.texts import COMPLIMENT_USAGE

logger = logging.getLogger(__name__)


async def send_compliment(
    message: Message,
    args: list[str],
    compliment_service: ComplimentService,
    target_resolver_service: TargetResolverService,
) -> None:
    target = await resolve_target(message, args, target_resolver_service)
    if target is None:
        await message.reply_text(COMPLIMENT_USAGE)
        return

    compliment = await compliment_service.compliment(message.chat_id, target.user_id, target.username, target.full_name)
    logger.info(
        "Compliment sent",
        extra={"event": "compliment_sent", "chat_id": message.chat_id, "target": target.display_name},
    )
    await message.reply_html(f"{target.display_name}, {html.escape(compliment)}")
