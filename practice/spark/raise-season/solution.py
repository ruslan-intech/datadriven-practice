from pyspark.sql import functions as F
from pyspark.sql import Windows

w = Window.partitionBy("department").orderBy(F.desc("salary"))

(
  spark.read.table("employees")
  .withColumn("rn", F.row_number().over(w))
  .filter(F.col("rn") < 11)
  .select(
    "department",
    "employee_id",
    "emp_name",
    "salary"    
  )
  .orderBy("department", F.desc("salary"))
)
