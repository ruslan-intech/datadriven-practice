WITH cte AS (
  SELECT
    user_id,
    AVG(session_duration_sec) AS avg_session
  FROM user_sessions us
  WHERE user_id = 197
  GROUP BY user_id
)
SELECT 
  cte.user_id,
  ci.content_id,
  ci.duration_seconds
FROM cte
JOIN content_items ci 
ON ci.duration_seconds <= avg_session
