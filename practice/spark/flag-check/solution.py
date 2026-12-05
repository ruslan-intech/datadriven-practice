from pyspark.sql import functions as F

df_feat_flags = spark.read.table("feat_flags")

df_out = (
  df_feat_flags
  .filter(F.col("rollout").isNull())
  .groupBy("owner")
  .agg(
    F.count("*").alias("unconfigured_flags"),
    F.sum(F.when(F.col("enabled") == True, 1).otherwise(0)).alias("enabled_count")
  )
)
