WITH cte AS (
  SELECT 
    svc_name,
    -- year(deploy_at) AS yda,
    SUM(CASE WHEN year(deploy_at) = 2025 THEN 1 ELSE 0 END) AS cnt_2025,
    SUM(CASE WHEN year(deploy_at) = 2026 THEN 1 ELSE 0 END) AS cnt_2026
  FROM deploy_logs dl
  WHERE EXISTS (SELECT 1 FROM svc_health sh WHERE sh.svc_name = dl.svc_name)
  GROUP BY 
    svc_name
)
SELECT 
  svc_name,
  cnt_2026 - cnt_2025 AS deploy_growth
FROM cte
ORDER BY deploy_growth DESC, svc_name
LIMIT 1;
