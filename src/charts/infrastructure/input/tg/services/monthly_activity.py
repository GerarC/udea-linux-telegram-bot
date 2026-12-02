import asyncio
import logging

from telegram import Message

from charts.domain.api.monthly_activity_service import MonthlyActivityService
from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.spi.chart_renderer_port import ChartRendererPort
from charts.domain.utils.constants import MONTHLY_ACTIVITY_WINDOW
from charts.infrastructure.input.tg.utils.texts import NO_ACTIVITY

logger = logging.getLogger(__name__)


async def send_monthly_activity_chart(
    message: Message,
    monthly_activity_service: MonthlyActivityService,
    renderer: ChartRendererPort[list[MonthlyActivity]],
) -> None:
    history = await monthly_activity_service.get_monthly_activity(message.chat_id)
    if not any(entry.message_count for entry in history):
        await message.reply_text(NO_ACTIVITY)
        return

    logger.info(
        "Group monthly activity chart viewed",
        extra={"event": "monthly_activity_viewed", "chat_id": message.chat_id},
    )
    chart = await asyncio.to_thread(renderer.render, history)
    await message.reply_photo(
        photo=chart,
        caption=f"📈 Actividad del grupo en los últimos {MONTHLY_ACTIVITY_WINDOW} meses",
    )
