SELECT
  svc_name,
  MAX(count) AS max_error_count
FROM err_tracks
WHERE month(first_at) BETWEEN 1 AND 6
GROUP BY svc_name
ORDER BY max_error_count DESC
