import asyncpg

from duels.infrastructure.output.postgres.utils.constants import (
    CREATE_DUELS_TABLE_SQL,
    CREATE_ONE_ACTIVE_DUEL_INDEX_SQL,
)


async def ensure_schema(pool: asyncpg.Pool) -> None:
    async with pool.acquire() as conn:
        await conn.execute(CREATE_DUELS_TABLE_SQL)
        await conn.execute(CREATE_ONE_ACTIVE_DUEL_INDEX_SQL)
