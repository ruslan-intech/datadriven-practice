SELECT 
  u.age_bucket,
  SUM(a.revenue) AS total_revenue
FROM ad_impressions a
JOIN users u
ON a.user_id = u.user_id
WHERE u.age_bucket IS NOT NULL
GROUP BY u.age_bucket
ORDER BY total_revenue DESC
