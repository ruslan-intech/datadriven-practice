from pyspark.sql import functions as F

(
  spark.read.table("server_logs")
  .groupBy("server_name")
  .agg(F.max("log_timestamp").alias("last_activity"))
  .orderBy(F.desc("last_activity"))
)
