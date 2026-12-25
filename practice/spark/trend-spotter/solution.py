from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("user_id").orderBy("transaction_date")

result = (
    spark.read.table("transactions")
    .withColumn("prev_amount", F.lag("total_amount").over(w))
    .select(
      "user_id",	
      "total_amount",
      "transaction_date",
      "prev_amount"
    )
)
