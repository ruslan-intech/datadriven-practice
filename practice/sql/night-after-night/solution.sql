WITH healthy AS (
  SELECT
    task_name,
    logical_date
  FROM pipeline_runs
  WHERE run_state IN ('success', 'skipped')
  GROUP BY task_name, logical_date
)
SELECT
  task_name,
  logical_date
FROM healthy
QUALIFY DATE_DIFF(
  'DAY',
  LAG(logical_date) OVER(PARTITION BY task_name ORDER BY logical_date),
  logical_date
) > 1
