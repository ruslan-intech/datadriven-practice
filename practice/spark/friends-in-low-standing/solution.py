from pyspark.sql import functions as F

df_transactions = spark.table("transactions")
df_users = spark.table("users")

df_out = (
    df_transactions
    .join(df_users, "user_id", "right")
    .groupBy("account_status")
    .agg(
        F.countDistinct("transaction_id").alias("transaction_count"),
        F.countDistinct("user_id").alias("user_count"),
        F.sum("total_amount").alias("total_revenue")
    )
    .where(F.col("transaction_count") > 50)
    .orderBy(F.desc("total_revenue"))
)
