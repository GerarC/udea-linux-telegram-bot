import logging

from telegram import Message

from package_info.domain.api.package_lookup_service import PackageLookupService
from package_info.infrastructure.input.tg.utils.formatting import format_package
from package_info.infrastructure.input.tg.utils.texts import USAGE_TEXT

logger = logging.getLogger(__name__)


async def send_package_info(message: Message, args: list[str], package_lookup_service: PackageLookupService) -> None:
    if not args:
        await message.reply_text(USAGE_TEXT)
        return

    name = " ".join(args)
    package = await package_lookup_service.lookup_package(name)
    logger.info(
        "Package found",
        extra={"event": "package_found", "chat_id": message.chat_id, "query": name, "package": package.name},
    )
    await message.reply_html(format_package(package))
