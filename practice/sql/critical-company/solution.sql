SELECT 
  region,
  AVG(cpu_pct) AS avg_cpu
FROM pod_assignments pa
JOIN infra_nodes in_
ON in_.node_id = pa.node_id
WHERE LOWER(pa.svc_name) IN ('payment-api', 'gateway', 'auth-svc')
GROUP BY region
