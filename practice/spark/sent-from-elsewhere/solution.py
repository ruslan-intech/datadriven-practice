from pyspark.sql import functions as F

df_transactions = spark.read.table("transactions")
df_products = spark.read.table("products")
df_page_views = spark.read.table("page_views")

df_usr = (
  df_transactions
  .join(df_products.filter(F.col("category") == "Electronics"), "product_id")
  .select("user_id")
  .distinct()
)

df_out = (
  df_page_views
  .join(df_usr, "user_id")
  .groupBy("user_id")
  .agg(F.count("*").alias("cnt"))
)

(
  df_out.select(F.avg("cnt").alias("avg_page_views"))
)
