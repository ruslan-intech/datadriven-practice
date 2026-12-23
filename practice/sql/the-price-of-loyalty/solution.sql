SELECT
  user_id,
  SUM(total_amount) AS total_spend
FROM transactions
WHERE date_diff('DAY', transaction_date, current_date) < 90
GROUP BY user_id
QUALIFY NTILE(3) OVER( ORDER BY total_spend DESC, user_id) = 1
