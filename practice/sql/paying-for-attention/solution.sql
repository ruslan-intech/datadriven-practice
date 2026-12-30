SELECT *
FROM ad_impressions
WHERE clicked = true
  AND ad_campaign IN (
    'RETARGETING_CART',
    'BRAND_AWARENESS_Q1'
  )
