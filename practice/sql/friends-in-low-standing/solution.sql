SELECT 
  account_status,
  COUNT(DISTINCT transaction_id) AS transaction_count,
  COUNT(DISTINCT u.user_id) AS user_count,
  SUM(total_amount) AS total_revenue
FROM transactions t
RIGHT JOIN users u
ON u.user_id = t.user_id
GROUP BY account_status
HAVING COUNT(DISTINCT transaction_id) > 50
ORDER BY total_revenue DESC
