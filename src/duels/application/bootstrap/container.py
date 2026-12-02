from dependency_injector import containers, providers

from duels.domain.usecase.duel_parser_usecase import DuelParserUsecase
from duels.domain.usecase.duel_preparation_usecase import DuelPreparationUsecase
from duels.domain.usecase.duel_registration_usecase import DuelRegistrationUsecase
from duels.domain.usecase.duel_resolution_usecase import DuelResolutionUsecase
from duels.domain.usecase.pending_duels_usecase import PendingDuelsUsecase
from duels.infrastructure.output.postgres.adapter.repository_adapter import PostgresDuelRepository
from duels.infrastructure.output.postgres.schema import ensure_schema


async def _ensure_duels_schema(pool):
    await ensure_schema(pool)
    yield None


class DuelsContainer(containers.DeclarativeContainer):
    """Wiring for the duels feature: one usecase per domain.api Protocol."""

    pool = providers.Dependency()

    schema_ready = providers.Resource(_ensure_duels_schema, pool=pool)

    repository_port = providers.Singleton(PostgresDuelRepository, pool=pool)

    parser_usecase = providers.Factory(DuelParserUsecase)
    preparation_usecase = providers.Factory(DuelPreparationUsecase, repository_port=repository_port)
    registration_usecase = providers.Factory(DuelRegistrationUsecase, repository_port=repository_port)
    resolution_usecase = providers.Factory(DuelResolutionUsecase, repository_port=repository_port)
    pending_duels_usecase = providers.Factory(PendingDuelsUsecase, repository_port=repository_port)
