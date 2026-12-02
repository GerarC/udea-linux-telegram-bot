from datetime import datetime

import asyncpg

from common.infrastructure.output.postgres.utils.helpers import upsert_member
from duels.domain.model.duel import Duel
from duels.domain.model.duelist import Duelist
from duels.domain.spi.duel_repository_port import DuelRepositoryPort
from duels.infrastructure.output.postgres.utils.constants import (
    CREATE_DUEL_SQL,
    FIND_MEMBER_BY_USERNAME_SQL,
    FINISH_DUEL_SQL,
    GET_PENDING_DUELS_SQL,
)


def _to_duel(row: asyncpg.Record) -> Duel:
    return Duel(
        id=row["id"],
        chat_id=row["chat_id"],
        message_id=row["message_id"],
        player_a=Duelist(
            user_id=row["player_a_id"],
            username=row["player_a_username"],
            full_name=row["player_a_full_name"],
        ),
        player_b=Duelist(
            user_id=row["player_b_id"],
            username=row["player_b_username"],
            full_name=row["player_b_full_name"],
        ),
        points=row["points"],
        ends_at=row["ends_at"],
    )


class PostgresDuelRepository(DuelRepositoryPort):
    """Implements DuelRepositoryPort against Postgres via asyncpg."""

    def __init__(self, pool: asyncpg.Pool) -> None:
        self._pool = pool

    async def find_member(self, chat_id: int, username: str) -> Duelist | None:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(FIND_MEMBER_BY_USERNAME_SQL, chat_id, username)
        if row is None:
            return None
        return Duelist(user_id=row["user_id"], username=row["username"], full_name=row["full_name"])

    async def create_duel(
        self,
        chat_id: int,
        message_id: int,
        player_a: Duelist,
        player_b: Duelist,
        points: int,
        ends_at: datetime,
    ) -> Duel | None:
        async with self._pool.acquire() as conn, conn.transaction():
            await upsert_member(conn, chat_id, player_a.user_id, player_a.username, player_a.full_name)
            await upsert_member(conn, chat_id, player_b.user_id, player_b.username, player_b.full_name)
            row = await conn.fetchrow(
                CREATE_DUEL_SQL, chat_id, message_id, player_a.user_id, player_b.user_id, points, ends_at
            )
        if row is None:
            return None
        return Duel(
            id=row["id"],
            chat_id=chat_id,
            message_id=message_id,
            player_a=player_a,
            player_b=player_b,
            points=points,
            ends_at=ends_at,
        )

    async def get_pending(self) -> list[Duel]:
        async with self._pool.acquire() as conn:
            rows = await conn.fetch(GET_PENDING_DUELS_SQL)
        return [_to_duel(row) for row in rows]

    async def finish_duel(self, duel_id: int, votes_a: int, votes_b: int, winner_side: str | None) -> Duel | None:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(FINISH_DUEL_SQL, duel_id, votes_a, votes_b, winner_side)
        return _to_duel(row) if row is not None else None
