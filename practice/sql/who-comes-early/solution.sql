WITH cte AS(
  SELECT
    DATE_FORMAT(signup_date, '%Y-%m') AS signup_year_month,
    YEAR(signup_date) AS signup_year,
    COUNT() AS cnt_signups
  FROM users
  WHERE MONTH(signup_date) BETWEEN 1 AND 7
  GROUP BY signup_year_month, signup_year
)
SELECT 
  signup_year, 
  ROUND(SUM(cnt_signups) * 1.0 / 7, 3) avg_monthly_signups
FROM cte
GROUP BY signup_year
