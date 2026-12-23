from pyspark.sql import functions as F
from pyspark.sql import Window

df_logs = spark.table("server_logs")

df_cte = (
    df_logs
    .filter(F.col("log_level") == "ERROR")
    .groupBy("server_name")
    .agg(
        F.count("*").alias("error_count")
    )
)

w = Window.orderBy(F.desc("error_count"), F.col("server_name"))

df_out = (
  df_cte
  .withColumn("rn", F.row_number().over(w))
  .filter(F.col("rn") == 1)
  .select("server_name", "error_count")
)
