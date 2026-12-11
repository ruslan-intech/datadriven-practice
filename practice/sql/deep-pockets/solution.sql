SELECT 
  user_id,
  SUM(total_amount) AS total_revenue
FROM transactions
WHERE date_format(transaction_date, '%Y-%m') = '2026-03'
GROUP BY user_id
