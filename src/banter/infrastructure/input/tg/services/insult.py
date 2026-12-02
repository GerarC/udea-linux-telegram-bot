import html
import logging

from telegram import Message

from banter.domain.api.insult_service import InsultService
from banter.domain.api.target_resolver_service import TargetResolverService
from banter.infrastructure.input.tg.services.target import resolve_target
from banter.infrastructure.input.tg.utils.texts import INSULT_USAGE

logger = logging.getLogger(__name__)


async def send_insult(
    message: Message,
    args: list[str],
    insult_service: InsultService,
    target_resolver_service: TargetResolverService,
) -> None:
    target = await resolve_target(message, args, target_resolver_service)
    if target is None:
        await message.reply_text(INSULT_USAGE)
        return

    insult = await insult_service.insult(message.chat_id, target.user_id, target.username, target.full_name)
    logger.info(
        "Insult sent",
        extra={"event": "insult_sent", "chat_id": message.chat_id, "target": target.display_name},
    )
    await message.reply_html(f"{target.display_name}, {html.escape(insult)}")
