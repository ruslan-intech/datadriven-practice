SELECT
  p. category,
  AVG(t.total_amount) AS avg_amount
FROM transactions t
JOIN products p
ON p.product_id = t.product_id
GROUP BY category
ORDER BY avg_amount DESC
LIMIT 3
