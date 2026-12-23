WITH err AS (
  SELECT 
    status,
    HOUR(call_time) AS hr
  FROM api_calls
  WHERE COALESCE(err_msg, '') != ''
)
SELECT 
  status,
  CASE WHEN hr < 12 THEN 'Morning'
       WHEN hr BETWEEN 12 AND 15 THEN 'Early Afternoon'
       ELSE 'Late Afternoon'
  END AS time_segment,
  COUNT(*) AS call_count,
  COUNT(*) * 1.0 / CASE WHEN hr < 12 THEN 12
         WHEN hr BETWEEN 12 AND 15 THEN 4
         ELSE 8
        END AS failures_per_hour
FROM err
GROUP BY STATUS, time_segment
QUALIFY DENSE_RANK() OVER(ORDER BY failures_per_hour DESC) < 5
