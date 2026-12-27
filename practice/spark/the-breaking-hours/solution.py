from pyspark.sql import functions as F
from pyspark.sql import Window

df_hr = (
  spark.read.table("api_calls")
  .filter(F.coalesce("err_msg", F.lit("")) != "")
  .withColumn("hour", F.hour("call_time"))
  .withColumn("time_segment", 
    F.when(F.col("hour") < 12, 'Morning')
     .when(F.col("hour") < 16, 'Early Afternoon')
     .otherwise('Late Afternoon')
  )
  .withColumn("hours",
    F.when(F.col("hour") < 12, 12)
     .when(F.col("hour") < 16, 4)
     .otherwise(8)
  )
)

w = Window.orderBy(F.desc("failures_per_hour"))

(
  df_hr
  .groupBy("status", "time_segment", "hours")
  .agg(
    F.count("*").alias("call_count"),
    (F.count("*") * 1.0 / F.col("hours")).alias("failures_per_hour")
  )
  .withColumn("dr", F.dense_rank().over(w))
  .filter(F.col("dr") < 5)
  .select("status", "time_segment", "call_count", "failures_per_hour")
)
