from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from news.domain.api.news_service import NewsService
from news.infrastructure.input.tg.services.news import send_news_item


@inject
async def on_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    news_service: NewsService = Provide[ApplicationContainer.news.usecase],
) -> None:
    message = update.effective_message
    if message is None or not message.text:
        return

    await send_news_item(message, message.text, news_service)
