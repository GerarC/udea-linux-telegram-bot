from datetime import date

import asyncpg

from charts.domain.model.daily_activity import DailyActivity
from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.model.ranked_user import RankedUser
from charts.domain.spi.chart_data_port import ChartDataPort
from charts.infrastructure.output.postgres.utils.constants import (
    GET_ALL_TIME_RANKING_SQL,
    GET_CHAT_MONTHLY_HISTORY_SQL,
    GET_DAILY_ACTIVITY_SQL,
    GET_MONTHLY_RANKING_SQL,
)


class PostgresChartDataAdapter(ChartDataPort):
    """Read-only implementation of ChartDataPort against Postgres via asyncpg."""

    def __init__(self, pool: asyncpg.Pool) -> None:
        self._pool = pool

    async def get_daily_activity(self, chat_id: int, since_date: date) -> list[DailyActivity]:
        async with self._pool.acquire() as conn:
            rows = await conn.fetch(GET_DAILY_ACTIVITY_SQL, chat_id, since_date)
        return [
            DailyActivity(
                activity_date=row["activity_date"],
                hour=row["hour_of_day"],
                message_count=row["message_count"],
            )
            for row in rows
        ]

    async def get_chat_monthly_history(self, chat_id: int, since_month: date) -> list[MonthlyActivity]:
        async with self._pool.acquire() as conn:
            rows = await conn.fetch(GET_CHAT_MONTHLY_HISTORY_SQL, chat_id, since_month)
        return [MonthlyActivity(period_month=row["period_month"], message_count=row["total"]) for row in rows]

    async def get_monthly_ranking(self, chat_id: int, period_month: date, limit: int) -> list[RankedUser]:
        async with self._pool.acquire() as conn:
            rows = await conn.fetch(GET_MONTHLY_RANKING_SQL, chat_id, period_month, limit)
        return [
            RankedUser(
                user_id=row["user_id"],
                username=row["username"],
                full_name=row["full_name"],
                message_count=row["message_count"],
            )
            for row in rows
        ]

    async def get_all_time_ranking(self, chat_id: int, limit: int) -> list[RankedUser]:
        async with self._pool.acquire() as conn:
            rows = await conn.fetch(GET_ALL_TIME_RANKING_SQL, chat_id, limit)
        return [
            RankedUser(
                user_id=row["user_id"],
                username=row["username"],
                full_name=row["full_name"],
                message_count=row["message_count"],
            )
            for row in rows
        ]
