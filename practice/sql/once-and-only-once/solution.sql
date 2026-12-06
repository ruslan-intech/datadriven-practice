WITH cte AS (
  SELECT 
    endpoint,
    latency as rarest_highest,
    ROW_NUMBER() OVER(PARTITION BY endpoint ORDER BY latency DESC) as RN
  FROM api_calls
)
SELECT 
  endpoint,
  rarest_highest
FROM cte
WHERE rn = 1
ORDER BY rarest_highest DESC
