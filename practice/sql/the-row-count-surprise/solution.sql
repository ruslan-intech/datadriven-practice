WITH user AS (
  SELECT user_id
  FROM users
),
adimpr AS (
  SELECT user_id
  FROM ad_impressions
),
inner_join AS (
  SELECT 
    count(*) AS row_count
  FROM user u
  JOIN adimpr a
  ON u.user_id = a.user_id
),
left_join AS (
  SELECT 
    count(*) AS row_count
  FROM user u
  LEFT JOIN adimpr a
  ON u.user_id = a.user_id
),
outer_join AS (
  SELECT 
    count(*) AS row_count
  FROM user u
  FULL OUTER JOIN adimpr a
  ON u.user_id = a.user_id
)
SELECT
  'inner_join', row_count
FROM inner_join
  UNION ALL
SELECT
  'left_join', row_count
FROM left_join
  UNION ALL
SELECT
  'full_outer_join', row_count
FROM outer_join
