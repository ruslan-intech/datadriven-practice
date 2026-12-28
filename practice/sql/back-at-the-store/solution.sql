SELECT 
   COUNT(*) * 1.0 / COUNT(distinct user_id)
FROM user_sessions
