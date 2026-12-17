from pyspark.sql import functions as F

df_products = spark.read.table("products")
df_transactions = spark.read.table("transactions")

df_in_stock = (
    df_products
    .filter(F.col("in_stock") == True)
    .select("product_id", "product_name")
)

df_last_7_days = (
    df_products
    .join(
        df_transactions,
        "product_id"
    )
    .filter(F.date_diff(F.current_date(), F.col("transaction_date")) <= 7)
    .select("product_id", "product_name")
)

df_out = df_in_stock.union(df_last_7_days).distinct()
