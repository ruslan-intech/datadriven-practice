WITH agg AS (
SELECT user_id,
       sum(total_amount) as total_spend,
       NTILE(3) OVER(ORDER BY sum(total_amount) DESC, user_id) AS BUCKET
FROM transactions
WHERE DATE_DIFF('DAY', transaction_date, CURRENT_DATE) < 90
GROUP BY user_id
)
SELECT 
  user_id,
  total_spend 
FROM agg
WHERE bucket = 1
