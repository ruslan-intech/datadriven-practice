SELECT DISTINCT
  department,
  salary
FROM employees
WHERE manager_id IS NOT NULL
QUALIFY DENSE_RANK() OVER(PARTITION BY department ORDER BY salary DESC) = 5
