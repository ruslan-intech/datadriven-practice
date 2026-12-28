from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("user_id").orderBy("transaction_date")

(
  spark.read.table("transactions")
  .filter(F.col("transaction_date") > '2025-12-31')
  .withColumn("prev_date", F.lag("transaction_date").over(w))
  .filter(F.date_diff("transaction_date", "prev_date").between(0, 7))
  .select("user_id").distinct()
)
