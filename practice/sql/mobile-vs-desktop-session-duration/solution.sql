SELECT 
  user_id,
  MAX(CASE WHEN d.device_type = 'mobile' THEN session_duration_sec ELSE NULL END) AS mobile,
  MAX(CASE WHEN d.device_type = 'desktop' THEN session_duration_sec ELSE NULL END) AS desktop
FROM user_sessions us
JOIN devices d
ON d.device_id = us.device_id
WHERE YEAR(session_start) = 2025 
GROUP BY user_id
