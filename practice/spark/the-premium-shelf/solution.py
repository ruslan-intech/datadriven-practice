from pyspark.sql import functions as F

df_transactions = spark.read.table("transactions")
df_products = spark.read.table("products")

(
    df_transactions
    .join(df_products, "product_id")
    .withColumn("product_name", F.lower("product_name"))
    .groupBy("product_id", "product_name")
    .agg((F.sum("total_amount") / F.sum("quantity")).alias("avg_unit_price"))
    .filter(F.col("avg_unit_price") >= 100)
    .select(
      "product_id",
      "product_name",
      "avg_unit_price"
    )
    .orderBy("product_id")
)
