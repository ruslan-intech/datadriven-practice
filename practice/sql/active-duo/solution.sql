SELECT DISTINCT(username) AS username
FROM users u
JOIN transactions t
ON t.user_id = u.user_id
JOIN user_sessions us
ON t.user_id = us.user_id
ORDER BY username
