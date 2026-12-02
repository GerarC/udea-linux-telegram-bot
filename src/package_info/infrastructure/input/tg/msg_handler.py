from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from common.application.bootstrap.container import ApplicationContainer
from package_info.domain.api.package_lookup_service import PackageLookupService
from package_info.infrastructure.input.tg.services.package_lookup import send_package_info


@inject
async def paquete_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    package_lookup_service: PackageLookupService = Provide[ApplicationContainer.package_info.package_lookup_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_package_info(message, context.args or [], package_lookup_service)
