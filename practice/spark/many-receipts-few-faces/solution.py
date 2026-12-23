from pyspark.sql import functions as F

(
  spark.read.table("transactions")
  .select(
    F.sum("total_amount").alias("total_revenue"),
    F.countDistinct("user_id").alias("unique_customers")
  )
)
