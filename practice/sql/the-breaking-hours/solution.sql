WITH hr AS (
  SELECT
    status,
    CASE WHEN HOUR(call_time) < 12 
       THEN 'Morning'
       WHEN HOUR(call_time) < 16 
       THEN 'Early Afternoon'
       ELSE 'Late Afternoon'
    END AS time_segment,
    CASE WHEN HOUR(call_time) < 12 THEN 12
         WHEN HOUR(call_time) < 16 THEN 4
         ELSE 8
    END AS hours
  FROM api_calls
  WHERE coalesce(err_msg, '') != ''
)
SELECT
  status,
  time_segment,
  COUNT(*) AS call_count,
  COUNT(*) * 1.0/ hours AS failures_per_hour
FROM hr
GROUP BY status, time_segment
QUALIFY DENSE_RANK() OVER(ORDER BY failures_per_hour DESC) < 5
