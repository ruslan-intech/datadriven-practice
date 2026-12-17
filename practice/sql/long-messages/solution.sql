WITH cte AS (
  SELECT
    author,	
    TRIM(message) AS message,
    LEN(TRIM(message)) AS message_length,
    AVG(LEN(TRIM(message))) OVER() AS avg_message_length
  FROM repo_commits
  WHERE COALESCE(message, '') != ''
)
SELECT
    author,	
    message,
    message_length
FROM cte
WHERE message_length > avg_message_length
ORDER BY message_length DESC
