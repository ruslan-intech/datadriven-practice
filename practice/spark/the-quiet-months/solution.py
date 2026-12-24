from pyspark.sql import functions as F
from pyspark.sql import Window

df_agg = (
  spark.read.table("transactions")
  .withColumn("revenue_year", F.year("transaction_date"))
  .withColumn("revenue_month", F.month("transaction_date"))
  .groupBy("user_id", "revenue_year", "revenue_month")
  .agg(F.sum("total_amount").alias("revenue"))
)

w = Window.partitionBy("user_id").orderBy("revenue_year", "revenue_month")

(
  df_agg
  .select(
    "user_id",
    "revenue_year",
    "revenue_month",
    "revenue",
    F.when(
      F.col("revenue_year") * 12 + F.col("revenue_month") - 
        F.lag(F.col("revenue_year") * 12 + F.col("revenue_month")).over(w) == 1, 
        F.col("revenue") - F.lag("revenue").over(w)
    ).otherwise(F.col("revenue")).alias("revenue_change")
  )
)
