WITH cte AS (
  SELECT 
    user_id,
    endpoint,
    call_time
  FROM api_calls
  WHERE user_id IS NOT NULL
  AND err_msg IS NOT NULL
  QUALIFY DATE_DIFF('minute', call_time, LAG(call_time) OVER (
      PARTITION BY  user_id, endpoint ORDER BY call_time)
    ) <= 5
)
SELECT 
    user_id,
    endpoint,
    COUNT(*) AS retry_count
FROM cte
GROUP BY     
  user_id,
  endpoint
ORDER BY retry_count DESC
