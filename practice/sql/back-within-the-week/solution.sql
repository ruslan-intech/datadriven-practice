WITH incl_prev AS (
  SELECT 
    user_id,
    transaction_date,
    LAG(transaction_date) OVER(PARTITION BY user_id ORDER BY transaction_date) as prev_date
  FROM transactions
  WHERE transaction_date > '2025-12-31'
)
SELECT DISTINCT
  user_id
FROM incl_prev
WHERE date_diff('DAY', prev_date, transaction_date) BETWEEN 0 AND 7
