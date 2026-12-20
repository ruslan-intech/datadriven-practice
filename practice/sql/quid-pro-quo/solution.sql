WITH cte AS (
  SELECT DISTINCT 
    repo_name,
    reviewer
  FROM code_reviews
)
SELECT 
  cr1.repo_name,
  cr1.reviewer AS first_engineer,
  cr2.reviewer AS second_engineer
FROM cte AS cr1
JOIN cte AS cr2
  ON cr2.repo_name = cr1.repo_name
  AND cr2.reviewer > cr1.reviewer
ORDER BY cr1.repo_name, first_engineer, second_engineer
