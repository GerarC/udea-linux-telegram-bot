import html

from confessions.domain.api.confession_title_service import ConfessionTitleService
from confessions.domain.model.confession import Confession


async def format_confession(confession: Confession, title_service: ConfessionTitleService) -> str:
    title = await title_service.get_random_title()
    content = html.escape(confession.content)
    return f'{title.emoji} <b>{title.title} #{confession.id}</b>\n\n"{content}"\n\n— {title.footer}'
