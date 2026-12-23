from pyspark.sql import functions as F

df_content_items = spark.read.table("content_items")

(
  df_content_items
  .groupBy("creator_id")
  .agg(
    F.avg("duration_seconds").alias("avg_duration"),
    F.sum("duration_seconds").alias("sum_duration")
  )
  .filter(F.col("sum_duration") >= 3600)
  .select("creator_id", "avg_duration")
  .orderBy(F.desc("avg_duration"))
)
