from dependency_injector.wiring import Provide, inject
from telegram import Update
from telegram.ext import ContextTypes

from banter.domain.api.add_compliment_service import AddComplimentService
from banter.domain.api.add_insult_service import AddInsultService
from banter.domain.api.compliment_service import ComplimentService
from banter.domain.api.insult_service import InsultService
from banter.domain.api.target_resolver_service import TargetResolverService
from banter.infrastructure.input.tg.services.compliment import send_compliment
from banter.infrastructure.input.tg.services.insult import send_insult
from banter.infrastructure.input.tg.services.phrases import add_compliment, add_insult
from common.application.bootstrap.container import ApplicationContainer


@inject
async def insultar_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    insult_service: InsultService = Provide[ApplicationContainer.banter.insult_usecase],
    target_resolver_service: TargetResolverService = Provide[ApplicationContainer.banter.target_resolver_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_insult(message, context.args or [], insult_service, target_resolver_service)


@inject
async def halagar_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    compliment_service: ComplimentService = Provide[ApplicationContainer.banter.compliment_usecase],
    target_resolver_service: TargetResolverService = Provide[ApplicationContainer.banter.target_resolver_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await send_compliment(message, context.args or [], compliment_service, target_resolver_service)


@inject
async def agregar_insulto_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    add_insult_service: AddInsultService = Provide[ApplicationContainer.banter.add_insult_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await add_insult(update, context, message, context.args or [], add_insult_service)


@inject
async def agregar_halago_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    add_compliment_service: AddComplimentService = Provide[ApplicationContainer.banter.add_compliment_usecase],
) -> None:
    message = update.effective_message
    if message is None:
        return

    await add_compliment(update, context, message, context.args or [], add_compliment_service)
