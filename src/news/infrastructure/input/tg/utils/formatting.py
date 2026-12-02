import html

from news.domain.model.news_item import NewsItem


def format_news_item(item: NewsItem) -> str:
    return f"📰 <b>{html.escape(item.title)}</b>\n<i>{html.escape(item.source)}</i>\n{html.escape(item.link)}"
