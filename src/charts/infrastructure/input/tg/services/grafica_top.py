import asyncio
import logging

from telegram.constants import ParseMode

from charts.domain.model.top_scope import TopScope
from charts.infrastructure.input.tg.dtos.subcommand import SubcommandContext
from charts.infrastructure.input.tg.utils.captions import top_caption
from charts.infrastructure.input.tg.utils.texts import NO_MESSAGES, USAGE_TEXT

logger = logging.getLogger(__name__)

_TOP_SCOPES: dict[str | None, TopScope] = {
    None: TopScope.BOTH,
    "mes": TopScope.MONTH,
    "total": TopScope.ALL_TIME,
}


async def grafica_top(context: SubcommandContext, args: list[str]) -> None:
    """Strategy: /grafica top [mes|total] - no argument means both panels."""
    message = context.message
    if len(args) > 1:
        await message.reply_text(USAGE_TEXT)
        return

    scope = _TOP_SCOPES.get(args[0].lower() if args else None)
    if scope is None:
        await message.reply_text(USAGE_TEXT)
        return

    ranking = await context.top_service.get_top(message.chat_id, scope)
    if not ranking.monthly and not ranking.all_time:
        await message.reply_text(NO_MESSAGES)
        return

    logger.info(
        "Chart viewed",
        extra={"event": "chart_viewed", "chart": "top", "chat_id": message.chat_id, "scope": scope.value},
    )
    chart = await asyncio.to_thread(context.top_renderer.render, ranking)
    await message.reply_photo(photo=chart, caption=top_caption(ranking), parse_mode=ParseMode.HTML)
