SELECT substring_index(TRIM(endpoint), '/', 4) AS endpoint
FROM api_calls
  UNION
SELECT substring_index(TRIM(endpoint), '/', 4)
FROM rate_limits
