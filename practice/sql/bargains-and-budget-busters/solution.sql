WITH cte AS (
  SELECT 
    svc_name,
    region,
    amount
  FROM cloud_costs
  WHERE amount IS NOT NULL
    UNION ALL
  SELECT 
    svc_name,
    region,
    amount
  FROM cost_allocs
  WHERE amount IS NOT NULL
),
rn AS (
  SELECT 
      svc_name,
      region,
      amount,
      ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount DESC) AS rn_max,
      ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount ASC) AS rn_min
  FROM cte  
  QUALIFY ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount DESC) = 1 
      OR ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount ASC) = 1
)
SELECT 
  region,
  max(CASE WHEN rn_max = 1 THEN svc_name END) AS most_expensive,
  min(CASE WHEN rn_min = 1 THEN svc_name END) AS cheapest
FROM rn
GROUP BY region
