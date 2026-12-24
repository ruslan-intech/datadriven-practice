SELECT
  owner,
  COUNT(*) AS unconfigured_flags,
  SUM(CASE WHEN enabled = True THEN 1 ELSE 0 END) AS enabled_count
FROM feat_flags
WHERE rollout IS NULL
GROUP BY owner
