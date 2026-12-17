from pyspark.sql import functions as F

df_ad_impressions = (
    spark.read.table("ad_impressions")
    .groupBy("ad_campaign")
    .agg(
        F.sum("revenue").alias("total_revenue")
    )
)
