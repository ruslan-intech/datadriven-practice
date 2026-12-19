from pyspark.sql import functions as F

df_transactions = spark.read.table("transactions")
df_products = spark.read.table("products")

(
    df_transactions
    .filter(F.col("total_amount") <= 500)
    .join(df_products, "product_id")
    .groupBy("user_id")
    .agg(F.count_distinct("category").alias("category_count"))
    .filter(F.col("category_count") != 1)
    .orderBy(F.desc("category_count"))
)
