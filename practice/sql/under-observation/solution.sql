WITH cte AS (
  SELECT 
    dl.svc_name,
    SUM(CASE WHEN year(deploy_at) = 2025 THEN 1 ELSE 0 END) AS d_2025,
    SUM(CASE WHEN year(deploy_at) = 2026 THEN 1 ELSE 0 END) AS d_2026
  FROM deploy_logs dl
  WHERE EXISTS (SELECT 1 FROM svc_health sh WHERE sh.svc_name = dl.svc_name)
  GROUP BY dl.svc_name
)
SELECT 
  svc_name,
  MAX(d_2026 - d_2025) AS deploy_growth
FROM cte
