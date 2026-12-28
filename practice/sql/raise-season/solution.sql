SELECT 
  department,
  employee_id,
  emp_name,
  salary
FROM employees
QUALIFY ROW_NUMBER() OVER(PARTITION BY department ORDER BY salary DESC) < 11
ORDER BY department, salary DESC
