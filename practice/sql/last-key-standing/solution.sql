SELECT
  token_id,
  owner_id,
  scope,	
  status,
  issued,
  expires,
  last_used,
  requests,
  ROW_NUMBER() OVER(
    PARTITION BY owner_id 
    ORDER BY last_used DESC,
    token_id DESC 
  )rn
FROM api_tokens
QUALIFY ROW_NUMBER() OVER(
    PARTITION BY owner_id 
    ORDER BY last_used DESC,
    token_id DESC 
  ) = 1
