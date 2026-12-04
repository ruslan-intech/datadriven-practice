from pyspark.sql import functions as F

df_transactions = spark.read.table("transactions")
df_products = spark.read.table("products")

max_date = (
  df_transactions
  .agg(F.max("transaction_date").alias("max_transaction_date"))
).first()["max_transaction_date"]

df_cte = (
  df_transactions
  .join(F.broadcast(df_products), "product_id")
  .select("product_id", "product_name", "transaction_date")
)

df_out = (
  df_cte
  .withColumn("date_diff", F.date_diff(F.lit(max_date), "transaction_date"))
  .filter(F.col("date_diff") < 6)
  .select("product_id", "product_name")
  .union(
    df_products
    .filter(F.col("in_stock") == True)
    .select("product_id", "product_name")
  )
  .distinct()
)
