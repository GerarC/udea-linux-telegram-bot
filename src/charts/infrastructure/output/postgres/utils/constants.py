# NOTE: charts is a read-only feature and owns no tables. These queries read the
# tables written by activity, so the SQL is intentionally duplicated here instead of
# importing another feature's infrastructure (see domain-architecture.md: a feature
# never imports another feature's domain/infrastructure directly).

GET_DAILY_ACTIVITY_SQL = """
SELECT activity_date, hour_of_day, message_count
FROM chat_activity_daily
WHERE chat_id = $1 AND activity_date >= $2
ORDER BY activity_date, hour_of_day
"""

GET_CHAT_MONTHLY_HISTORY_SQL = """
SELECT period_month, COALESCE(SUM(message_count), 0)::bigint AS total
FROM user_message_stats
WHERE chat_id = $1 AND period_month >= $2
GROUP BY period_month
ORDER BY period_month
"""

GET_MONTHLY_RANKING_SQL = """
SELECT gm.user_id, gm.username, gm.full_name, ums.message_count
FROM user_message_stats ums
JOIN group_members gm ON gm.chat_id = ums.chat_id AND gm.user_id = ums.user_id
WHERE ums.chat_id = $1 AND ums.period_month = $2
ORDER BY ums.message_count DESC
LIMIT $3
"""

GET_ALL_TIME_RANKING_SQL = """
SELECT gm.user_id, gm.username, gm.full_name, SUM(ums.message_count)::bigint AS message_count
FROM user_message_stats ums
JOIN group_members gm ON gm.chat_id = ums.chat_id AND gm.user_id = ums.user_id
WHERE ums.chat_id = $1
GROUP BY gm.user_id, gm.username, gm.full_name
ORDER BY message_count DESC
LIMIT $2
"""
