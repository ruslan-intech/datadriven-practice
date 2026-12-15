from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("user_id", "endpoint").orderBy("call_time")

df_api_calls = spark.read.table("api_calls")

df_calc = (
  df_api_calls
  .filter(F.col("user_id").isNotNull())
  .withColumn("prev_time", F.lag("call_time").over(w))
  .withColumn(
    "sec_diff",
    F.unix_timestamp("call_time") - F.unix_timestamp("prev_time")
  )
)

df_out = (
  df_calc
  .filter(F.col("err_msg").isNotNull() & (F.col("sec_diff") <= 300))
  .groupBy("user_id", "endpoint")
  .agg(F.count("*").alias("retry_count"))
  .orderBy(F.desc("retry_count"), "user_id", "endpoint")
)
