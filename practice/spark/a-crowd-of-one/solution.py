from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("user_id").orderBy("transaction_date")

(
  spark.read.table("api_calls")
  .groupBy("endpoint")
  .agg(F.countDistinct("user_id").alias("user_count"))
  .orderBy(F.desc("user_count"))
)
