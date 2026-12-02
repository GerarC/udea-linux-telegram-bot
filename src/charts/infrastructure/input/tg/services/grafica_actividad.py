import asyncio
import logging

from telegram.constants import ParseMode

from charts.infrastructure.input.tg.dtos.subcommand import SubcommandContext
from charts.infrastructure.input.tg.utils.captions import heatmap_caption
from charts.infrastructure.input.tg.utils.texts import NO_RECENT_ACTIVITY, USAGE_TEXT

logger = logging.getLogger(__name__)


async def grafica_actividad(context: SubcommandContext, args: list[str]) -> None:
    """Strategy: /grafica actividad - rejects any extra argument."""
    message = context.message
    if args:
        await message.reply_text(USAGE_TEXT)
        return

    heatmap = await context.heatmap_service.get_heatmap(message.chat_id)
    if heatmap.total_messages == 0:
        await message.reply_text(NO_RECENT_ACTIVITY)
        return

    logger.info(
        "Chart viewed",
        extra={"event": "chart_viewed", "chart": "heatmap", "chat_id": message.chat_id},
    )
    # NOTE: matplotlib is CPU-bound and serialized by the renderer's own lock;
    # to_thread keeps the event loop free while the strategy draws.
    chart = await asyncio.to_thread(context.heatmap_renderer.render, heatmap)
    await message.reply_photo(photo=chart, caption=heatmap_caption(heatmap), parse_mode=ParseMode.HTML)
