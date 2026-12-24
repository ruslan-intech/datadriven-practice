WITH agg AS (
  SELECT
    user_id,
    year(transaction_date) as revenue_year,
    month(transaction_date) as revenue_month,
    sum(total_amount) as revenue    
  FROM transactions
  group by user_id, revenue_year, revenue_month
)
SELECT 
  user_id,
  revenue_year,
  revenue_month,
  revenue,
  CASE WHEN 
    (revenue_year * 12 + revenue_month) - LAG(revenue_year * 12 + revenue_month) OVER w = 1
  THEN revenue - LAG(revenue) OVER w
  ELSE revenue END AS revenue_change
FROM agg
WINDOW w AS (PARTITION BY user_id ORDER BY revenue_year, revenue_month);
