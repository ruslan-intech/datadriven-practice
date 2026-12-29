SELECT
  category,
  COUNT(DISTINCT t.product_id) AS products_sold,
  SUM(total_amount) AS total_revenue
FROM transactions T
JOIN products P
ON P.product_id = t.product_id
WHERE in_stock = True
GROUP BY category
ORDER BY total_revenue DESC
