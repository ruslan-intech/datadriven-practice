WITH usr AS (
  SELECT DISTINCT
    T.user_id  
  FROM transactions T
  JOIN products P
  ON P.product_id = T.product_id
  WHERE P.category = 'Electronics'
),
out AS (
  SELECT 
    PV.user_id,
    COUNT(*) AS cnt
  FROM page_views PV
  JOIN usr T
  ON PV.user_id = T.user_id
  GROUP BY PV.user_id
)
SELECT 
  AVG(cnt) AS avg_page_views
FROM out
