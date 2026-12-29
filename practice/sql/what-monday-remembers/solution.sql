WITH cte_ AS (
  SELECT
    product_category,	
    sale_date,
    SUM(revenue) sum_revenue
  FROM store_sales_raw 
  WHERE dayofweek(sale_date) not in (0, 6)
  GROUP BY 
    product_category,	
    sale_date
)
SELECT 
    product_category,	
    sale_date,
    AVG(sum_revenue) OVER(PARTITION BY product_category ORDER BY sale_date RANGE BETWEEN INTERVAL 6 DAYS PRECEDING AND CURRENT ROW) AS rolling_avg_revenue 
FROM cte_
