WITH cte AS (
  SELECT 
    platform,
    COUNT() AS total,
    SUM(CASE WHEN opened = True THEN 1 ELSE 0 END) AS confirmation,
    SUM(CASE WHEN opened != True THEN 1 ELSE 0 END) AS ignored
  FROM push_notifs_2fa
  WHERE status = 'delivered'
  GROUP BY platform
)
SELECT 
  platform,
  ROUND(Confirmation * 1.0 / total, 2 ) AS confirmation_rate,
  ROUND(Ignored * 1.0/ total, 2) AS ignored_rate
FROM cte
