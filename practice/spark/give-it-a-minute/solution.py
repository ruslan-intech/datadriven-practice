from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("user_id", "endpoint").orderBy("call_time")

(
  spark.read.table("api_calls")
  .filter((F.col("user_id").isNotNull()) & (F.col("err_msg").isNotNull()))
  .withColumn("prev_call", F.lag("call_time").over(w))
  .filter((F.col("call_time").cast("long") - F.col("prev_call").cast("long"))/60.0<=5)
  .groupBy("user_id", "endpoint")
  .agg(
    F.count("*").alias("retry_count")
  )
  .orderBy(F.desc("retry_count"))
)
