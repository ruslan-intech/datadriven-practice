WITH per_day_svc AS (
  SELECT
    bill_date,
    svc_name,
    SUM(amount) AS total_svc_amount,
    SUM(SUM(amount)) OVER (PARTITION BY bill_date) AS day_total,
    ROW_NUMBER() OVER (PARTITION BY bill_date
                       ORDER BY SUM(amount) DESC, svc_name) AS rn
  FROM cloud_costs
  WHERE acct_id IS NOT NULL
  GROUP BY bill_date, svc_name
),
shifted AS (
  SELECT
    LEAD(bill_date) OVER (ORDER BY bill_date) AS bill_day,
    svc_name,
    total_svc_amount AS total_amount,
    day_total        AS prior_day_total
  FROM per_day_svc
  WHERE rn = 1
)
SELECT *
FROM shifted
WHERE bill_day IS NOT NULL
ORDER BY bill_day;
