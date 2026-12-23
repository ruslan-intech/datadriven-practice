SELECT 
  product_id,
  product_name
FROM products
WHERE in_stock = true
  UNION
  SELECT 
    P.product_id,
    P.product_name
  FROM products P
  JOIN transactions T
  ON T.product_id = P.product_id
WHERE date_diff('day', transaction_date, current_date) <= 7
