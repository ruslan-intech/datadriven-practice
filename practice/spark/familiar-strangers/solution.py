from pyspark.sql import functions as F

df_api_calls = (
    spark.read.table("api_calls")
    .withColumn("endpoint", F.substring_index(F.trim("endpoint"), "/", 4))
    .select("endpoint")
)

df_rate_limits = (
    spark.read.table("rate_limits")
    .withColumn("endpoint", F.substring_index(F.trim("endpoint"), "/", 4))
    .select("endpoint")
)

df_api_calls.union(df_rate_limits).distinct()
