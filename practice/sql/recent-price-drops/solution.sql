WITH cte AS (
  SELECT 
    P.product_id,
    P.product_name,
    CURRENT_DATE as MAX_DATE,
    transaction_date,
    p.in_stock
  FROM products P
  JOIN transactions T
  ON T.product_id = P.product_id
)
SELECT 
  product_id,
  product_name
FROM products
WHERE in_stock = true
  UNION
SELECT 
  product_id,
  product_name
FROM cte
WHERE date_diff('day', transaction_date, MAX_DATE) <= 7
