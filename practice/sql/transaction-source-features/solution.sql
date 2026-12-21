SELECT DISTINCT
  feat_name
FROM ml_features
WHERE source = 'user_sessions'
AND avg_val IS NULL
ORDER BY feat_name
