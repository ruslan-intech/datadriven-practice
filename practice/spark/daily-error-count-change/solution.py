from pyspark.sql import functions as F
from pyspark.sql import Window

df_err_tracks = spark.read.table("err_tracks")

df_aggr = (
  df_err_tracks
  .withColumn("error_date", F.to_date("first_at"))
  .groupBy("error_date")
  .agg(F.count().alias("error_count"))
)

w = Window.orderBy("error_date")

out = (
  df_aggr
  .withColumn("prev_count", F.lag("error_count").over(w))
  .select(
    "error_date", 
    "error_count",
    "prev_count",
    (F.col("error_count") - F.col("prev_count")).alias("day_over_day_change") 
  )
)
