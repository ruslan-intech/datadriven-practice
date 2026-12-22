SELECT
  manager_id,
  SUM(t.total_amount) / SUM(t.quantity) AS avg_payment_per_item
FROM employees e
JOIN transactions t 
ON t.user_id = e.user_id
WHERE manager_id IS NOT NULL
GROUP BY manager_id
ORDER BY avg_payment_per_item DESC
limit 3
