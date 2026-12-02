import logging

from telegram import Message, Update
from telegram.constants import ParseMode

from user_info.domain.api.user_info_service import UserInfoService
from user_info.domain.api.username_resolver_service import UsernameResolverService
from user_info.infrastructure.input.tg.services.target import resolve_user_info_target
from user_info.infrastructure.input.tg.utils.formatting import format_user_info
from user_info.infrastructure.input.tg.utils.texts import no_info_text

logger = logging.getLogger(__name__)


async def send_user_info(
    update: Update,
    message: Message,
    args: list[str],
    user_info_service: UserInfoService,
    username_resolver_service: UsernameResolverService,
) -> None:
    target = await resolve_user_info_target(update, message, args, username_resolver_service)
    if target is None:
        return

    info = await user_info_service.get_user_info(message.chat_id, target.user_id, target.username, target.full_name)
    if not info.sections:
        await message.reply_text(no_info_text(target.display_name))
        return

    logger.info(
        "User info viewed",
        extra={"event": "user_info_viewed", "chat_id": message.chat_id, "target_id": target.user_id},
    )
    await message.reply_text(format_user_info(target.display_name, info), parse_mode=ParseMode.HTML)
