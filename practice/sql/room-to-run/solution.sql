WITH cte AS (
  SELECT
    job_name,
    SUM(rows_done) ss
  FROM batch_jobs
  GROUP BY job_name
),
ss1 AS (
  SELECT 
    job_name,
    ROW_NUMBER() OVER(ORDER BY ss DESC) AS RNK
  FROM cte
)
SELECT 
  job_name, 
  rnk
FROM ss1
WHERE rnk < 6
