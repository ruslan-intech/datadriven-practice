from pyspark.sql import functions as F

(
    spark.read.table("content_items")
    .where(F.col("creator_id").isNotNull())
    .groupBy("creator_id")
    .agg(F.count("content_type").alias("count"))
    .where(F.col("count")>3)
    .select(
      "creator_id"
    )
)
