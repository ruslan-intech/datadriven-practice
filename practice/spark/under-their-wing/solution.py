from pyspark.sql import functions as F
from pyspark.sql import Window

df_employees = spark.read.table("employees")
df_transactions = spark.read.table("transactions")

(
  df_employees
  .filter(F.col("manager_id").isNotNull())
  .join(df_transactions, "user_id")  
  .groupBy("manager_id")
  .agg(
    (F.sum("total_amount") / F.sum("quantity")).alias("avg_payment_per_item")
  )
  .orderBy(F.desc("avg_payment_per_item"))
  .limit(3)
)
