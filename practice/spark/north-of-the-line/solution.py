from pyspark.sql import functions as F

(
  spark.read.table("employees")
  .filter(F.col("salary") > 100000)
  .select(
    "employee_id",	
    "emp_name",	
    "department",
    "salary"
  )
 )
