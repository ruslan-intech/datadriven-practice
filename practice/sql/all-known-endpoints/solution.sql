SELECT
  SUBSTRING_INDEX(TRIM(endpoint), '/', 4) AS endpoint
FROM api_calls
  UNION
SELECT
  SUBSTRING_INDEX(TRIM(endpoint), '/', 4)
FROM rate_limits
