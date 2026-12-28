WITH electronics_buyers AS (
  SELECT DISTINCT
    t.user_id
  FROM transactions AS t
  JOIN products AS p
    ON p.product_id = t.product_id
  WHERE p.category = 'Electronics'
),
buyer_count AS (
  SELECT
    COUNT(*) AS buyers
  FROM electronics_buyers
),
visit_count AS (
  SELECT
    COUNT(*) AS total_views
  FROM page_views AS pv
  JOIN electronics_buyers AS b
    ON b.user_id = pv.user_id
)
SELECT
  vc.total_views * 1.0 / bc.buyers AS avg_page_views
FROM visit_count AS vc
CROSS JOIN buyer_count AS bc
