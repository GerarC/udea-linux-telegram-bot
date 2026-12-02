from dependency_injector import containers, providers

from activity.application.bootstrap.container import ActivityContainer
from banter.application.bootstrap.container import BanterContainer
from charts.application.bootstrap.container import ChartsContainer
from common.infrastructure.configuration.settings import load_settings
from common.infrastructure.output.postgres.pool import init_pool
from confessions.application.bootstrap.container import ConfessionsContainer
from duels.application.bootstrap.container import DuelsContainer
from horoscope.application.bootstrap.container import HoroscopeContainer
from news.application.bootstrap.container import NewsContainer
from package_info.application.bootstrap.container import PackageInfoContainer
from points.application.bootstrap.container import PointsContainer
from polls.application.bootstrap.container import PollsContainer
from reminders.application.bootstrap.container import RemindersContainer
from user_info.application.bootstrap.container import UserInfoContainer

_settings = load_settings()


class ApplicationContainer(containers.DeclarativeContainer):
    """Root container: aggregates each feature's container and shares the DB pool."""

    db_pool = providers.Resource(
        init_pool,
        host=_settings.db_host,
        port=_settings.db_port,
        database=_settings.db_name,
        user=_settings.db_user,
        password=_settings.db_password,
    )

    news = providers.Container(NewsContainer, pool=db_pool)
    points = providers.Container(PointsContainer, pool=db_pool)
    duels = providers.Container(DuelsContainer, pool=db_pool)
    confessions = providers.Container(ConfessionsContainer, pool=db_pool)
    banter = providers.Container(BanterContainer, pool=db_pool)
    polls = providers.Container(PollsContainer, pool=db_pool)
    horoscope = providers.Container(HoroscopeContainer, pool=db_pool)
    package_info = providers.Container(PackageInfoContainer)
    reminders = providers.Container(RemindersContainer, pool=db_pool)

    # NOTE: /stats_grupo (activity) shows its own numbers plus one line per feature
    # that implements GroupStatsProviderPort - add new ones here as they show up.
    group_stats_providers = providers.List(
        points.group_stats_provider,
        polls.group_stats_provider,
        banter.group_stats_provider,
    )

    activity = providers.Container(ActivityContainer, pool=db_pool, group_stats_providers=group_stats_providers)

    # NOTE: charts is a read-only feature - it reads activity's tables but owns none.
    charts = providers.Container(ChartsContainer, pool=db_pool)

    # NOTE: /gdb fans out to every feature's user_info_provider. A feature that
    # has per-user data to show just adds its own provider here - see
    # common/domain/spi/user_info_provider_port.py.
    user_info_providers = providers.List(
        points.user_info_provider,
        activity.user_info_provider,
        polls.user_info_provider,
        banter.user_info_provider,
    )

    user_info = providers.Container(UserInfoContainer, info_providers=user_info_providers, pool=db_pool)
