from pyspark.sql import functions as F

df_ad_impressions = spark.read.table("ad_impressions")
df_users = spark.read.table("users")

out = (
  df_ad_impressions
  .join(df_users, "user_id")
  .filter(F.col("age_bucket").isNotNull())
  .groupBy(F.col("age_bucket"))
  .agg(F.sum("revenue").alias("total_revenue"))
  .orderBy(F.desc("total_revenue"))
)
