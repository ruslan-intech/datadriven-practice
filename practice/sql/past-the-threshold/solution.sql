SELECT
  u.user_id,
  count(*) AS session_count
FROM user_sessions us
JOIN users u
ON u.user_id = us.user_id
GROUP BY u.user_id
HAVING COUNT(*) > 3
