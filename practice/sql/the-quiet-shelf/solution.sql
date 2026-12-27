WITH no_trans AS
(
  SELECT 
    product_id
  FROM products
    EXCEPT
  SELECT 
    product_id
  FROM transactions
)
SELECT 
  p.product_id,	
  product_name,	
  category
FROM products p
JOIN no_trans n_t
  ON p.product_id = n_t.product_id
