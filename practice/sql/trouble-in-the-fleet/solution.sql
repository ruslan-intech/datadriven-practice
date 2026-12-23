WITH cte AS (
  SELECT 
    server_name,
    COUNT(*) AS error_count
  FROM server_logs
  WHERE log_level = 'ERROR'
  GROUP BY server_name 
)
SELECT 
  server_name,
  error_count
FROM cte
QUALIFY ROW_NUMBER() OVER(ORDER BY error_count DESC, server_name) = 1
