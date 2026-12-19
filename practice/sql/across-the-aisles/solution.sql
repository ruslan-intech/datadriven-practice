WITH cte AS (
  SELECT t.user_id,
         t.product_id
  FROM transactions t
  WHERE t.total_amount <= 500
)
SELECT 
  t.user_id,
  COUNT(DISTINCT p.category) AS category_count
FROM cte t
JOIN products p
  ON p.product_id = t.product_id
GROUP BY t.user_id
HAVING COUNT(DISTINCT p.category) != 1
ORDER BY category_count DESC
