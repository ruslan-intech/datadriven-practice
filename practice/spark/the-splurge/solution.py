from pyspark.sql import functions as F

df_transactions = spark.read.table("transactions")
df_products = spark.read.table("products")

df_out = (
    df_transactions
    .join(df_products, "product_id")
    .groupBy("category")
    .agg(F.avg("total_amount").alias("avg_amount"))
    .orderBy(F.desc("avg_amount"))
    .limit(3)
)
