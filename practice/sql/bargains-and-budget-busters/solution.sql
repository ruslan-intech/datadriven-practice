WITH un AS (
  SELECT 
    region,
    svc_name,
    amount
  FROM cloud_costs
  WHERE amount IS NOT NULL
  UNION ALL
  SELECT
    region,
    svc_name,
    amount
  FROM cost_allocs
  WHERE amount IS NOT NULL
),
rn AS (
    SELECT 
        region,
        svc_name,
        amount,
        ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount DESC) most_expensive,
        ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount) CHEAPEST
    FROM un
    QUALIFY ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount DESC) = 1
    OR ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount) = 1
)
SELECT
  region,
  max(CASE WHEN most_expensive = 1 THEN svc_name END) AS most_expensive,   -- 2)
  max(CASE WHEN CHEAPEST  = 1 THEN svc_name END) AS cheapest          -- 2)
FROM rn
GROUP BY region
ORDER BY region;
