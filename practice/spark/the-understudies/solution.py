from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("department").orderBy(F.desc("salary"))

(
  spark.read.table("employees")
  .filter(F.col("manager_id").isNotNull())
  .withColumn("rank", F.dense_rank().over(w))
  .filter(F.col("rank") == 5)
  .select("department", "salary")
  .distinct()
)
