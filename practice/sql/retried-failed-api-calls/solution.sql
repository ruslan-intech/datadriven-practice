WITH cte AS (
  SELECT
    user_id,
    endpoint, 
    DATE_DIFF(
      'minute', 
      call_time,
      LAG(call_time) OVER(PARTITION BY user_id, endpoint ORDER BY call_time DESC)
    ) AS min_diff
  FROM api_calls
  WHERE status > 399
)
SELECT 
    user_id,
    endpoint, 
    COUNT(*) AS retry_count
FROM cte
WHERE min_diff <= 5
GROUP BY 
    user_id,
    endpoint
ORDER BY retry_count DESC, user_id
