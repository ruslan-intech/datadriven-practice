from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.orderBy(F.desc("salary"))

(
  spark.read.table("employees")
  .withColumn("dr", F.dense_rank().over(w))
  .filter(F.col("dr") == 3)
  .select(
    "employee_id",
    "emp_name",	
    "department",
    "salary"    
  )
 )
