from pyspark.sql import functions as F
from pyspark.sql import Window

df_transactions = spark.table("batch_jobs")
w = Window.orderBy(F.desc("error_count"), F.col("server_name"))

df_cte1 = (
    df_transactions
    .groupBy("job_name")
    .agg(F.sum("rows_done").alias("ss"))
)

w = Window.orderBy(F.desc("ss"))

df_out = (
    df_cte1
    .withColumn("rnk", F.row_number().over(w))
    .filter(F.col("rnk") < 6)
    .select("job_name", "rnk")
)
