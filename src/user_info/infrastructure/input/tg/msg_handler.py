from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from user_info.domain.api.user_info_service import UserInfoService
from user_info.domain.api.username_resolver_service import UsernameResolverService
from user_info.infrastructure.input.tg.services.gdb import send_user_info


@inject
async def gdb_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    user_info_service: UserInfoService = Provide[ApplicationContainer.user_info.usecase],
    username_resolver_service: UsernameResolverService = Provide[
        ApplicationContainer.user_info.username_resolver_usecase
    ],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_user_info(update, message, context.args or [], user_info_service, username_resolver_service)
