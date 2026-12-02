CREATE_DUELS_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS duels (
    id BIGSERIAL PRIMARY KEY,
    chat_id BIGINT NOT NULL,
    message_id BIGINT NOT NULL,
    player_a_id BIGINT NOT NULL,
    player_b_id BIGINT NOT NULL,
    points INT NOT NULL,
    ends_at TIMESTAMPTZ NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',
    winner_id BIGINT,
    votes_a INT,
    votes_b INT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT duels_status_check CHECK (status IN ('active', 'finished')),
    FOREIGN KEY (chat_id, player_a_id) REFERENCES group_members (chat_id, user_id),
    FOREIGN KEY (chat_id, player_b_id) REFERENCES group_members (chat_id, user_id),
    FOREIGN KEY (chat_id, winner_id) REFERENCES group_members (chat_id, user_id)
)
"""

# NOTE: one active duel per chat, enforced by the DB instead of a check-then-insert
# (the bot runs with concurrent_updates=True). See postgres.md.
CREATE_ONE_ACTIVE_DUEL_INDEX_SQL = """
CREATE UNIQUE INDEX IF NOT EXISTS idx_duels_one_active_per_chat
ON duels (chat_id)
WHERE status = 'active'
"""

FIND_MEMBER_BY_USERNAME_SQL = """
SELECT user_id, username, full_name
FROM group_members
WHERE chat_id = $1 AND username <> '' AND lower(username) = lower($2)
ORDER BY updated_at DESC
LIMIT 1
"""

CREATE_DUEL_SQL = """
INSERT INTO duels (chat_id, message_id, player_a_id, player_b_id, points, ends_at)
VALUES ($1, $2, $3, $4, $5, $6)
ON CONFLICT DO NOTHING
RETURNING id
"""

GET_PENDING_DUELS_SQL = """
SELECT d.id, d.chat_id, d.message_id, d.points, d.ends_at,
       pa.user_id AS player_a_id, pa.username AS player_a_username,
       pa.full_name AS player_a_full_name,
       pb.user_id AS player_b_id, pb.username AS player_b_username,
       pb.full_name AS player_b_full_name
FROM duels d
JOIN group_members pa ON pa.chat_id = d.chat_id AND pa.user_id = d.player_a_id
JOIN group_members pb ON pb.chat_id = d.chat_id AND pb.user_id = d.player_b_id
WHERE d.status = 'active'
ORDER BY d.ends_at ASC
"""

# NOTE: atomic check-and-set - only the first caller to resolve an active duel
# gets a row back, so a stale/duplicated job can't award the prize twice.
FINISH_DUEL_SQL = """
WITH finished AS (
    UPDATE duels
    SET status = 'finished',
        votes_a = $2,
        votes_b = $3,
        winner_id = CASE $4::text
            WHEN 'a' THEN player_a_id
            WHEN 'b' THEN player_b_id
            ELSE NULL
        END
    WHERE id = $1 AND status = 'active'
    RETURNING id, chat_id, message_id, player_a_id, player_b_id, points, ends_at
)
SELECT f.id, f.chat_id, f.message_id, f.points, f.ends_at,
       pa.user_id AS player_a_id, pa.username AS player_a_username,
       pa.full_name AS player_a_full_name,
       pb.user_id AS player_b_id, pb.username AS player_b_username,
       pb.full_name AS player_b_full_name
FROM finished f
JOIN group_members pa ON pa.chat_id = f.chat_id AND pa.user_id = f.player_a_id
JOIN group_members pb ON pb.chat_id = f.chat_id AND pb.user_id = f.player_b_id
"""
