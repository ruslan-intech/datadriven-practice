SELECT
  ARRAY_JOIN(SLICE(SPLIT(TRIM(endpoint), '/'), 1, 4), '/') AS endpoint
FROM api_calls
  UNION
SELECT
  ARRAY_JOIN(SLICE(SPLIT(TRIM(endpoint), '/'), 1, 4), '/')
FROM rate_limits
