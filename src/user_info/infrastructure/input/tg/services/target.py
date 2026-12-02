from telegram import Message, Update

from common.infrastructure.input.tg.display_name import display_name as format_display_name
from common.infrastructure.input.tg.display_name import mention_html
from common.infrastructure.input.tg.mentioned_user import mentioned_user
from user_info.domain.api.username_resolver_service import UsernameResolverService
from user_info.infrastructure.input.tg.dtos.user_info_target import UserInfoTarget


async def resolve_user_info_target(
    update: Update,
    message: Message,
    args: list[str],
    username_resolver_service: UsernameResolverService,
) -> UserInfoTarget | None:
    # NOTE: reply-to-message takes priority over a tagged @username, since Telegram gives
    # us the real User straight away - a typed @username only resolves if the bot has
    # already seen that person post in this chat (see UsernameResolverService).
    reply_user = message.reply_to_message.from_user if message.reply_to_message else None
    if reply_user is None:
        reply_user = mentioned_user(message)
    if reply_user is not None:
        return UserInfoTarget(
            display_name=format_display_name(reply_user),
            user_id=reply_user.id,
            username=reply_user.username or "",
            full_name=reply_user.full_name,
        )

    if args:
        typed_username = " ".join(args).lstrip("@")
        target_id = await username_resolver_service.resolve_username(message.chat_id, typed_username)
        return UserInfoTarget(
            display_name=mention_html(target_id, f"@{typed_username}"),
            user_id=target_id,
            username=typed_username,
            full_name="",
        )

    user = update.effective_user
    if user is None:
        return None
    return UserInfoTarget(
        display_name=format_display_name(user),
        user_id=user.id,
        username=user.username or "",
        full_name=user.full_name,
    )
