from telegram import Message, User

from activity.domain.api.activity_service import ActivityService


async def register_message(message: Message, user: User, activity_service: ActivityService) -> None:
    if not message.text:
        return

    await activity_service.register_message(message.chat_id, user.id, user.username or "", user.full_name)
