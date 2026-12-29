from pyspark.sql import functions as F

(
    spark.read.table("err_tracks")
    .filter(F.month("first_at").between(1, 6))
    .groupBy("svc_name")
    .agg(F.max("count").alias("max_error_count"))
    .orderBy(F.desc("max_error_count"))
)
