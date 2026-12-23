from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("user_id").orderBy("transaction_date").rowsBetween(-6, Window.currentRow)

(
  spark.read.table("transactions")
  .select(
    "user_id",
    "transaction_date",
    "total_amount",    
    F.sum("total_amount").over(w).alias("total_revenue")
  )
)
