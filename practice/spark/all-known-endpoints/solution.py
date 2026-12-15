df_api_calls = (
  spark.read.table("api_calls")
  .select(F.substring_index(F.trim("endpoint"), '/', 4).alias("endpoint"))
)

df_rate_limits = (
  spark.read.table("rate_limits")
  .select(F.substring_index(F.trim("endpoint"), '/', 4).alias("endpoint"))
)

df_out = (
  df_api_calls
  .union(df_rate_limits)
  .distinct()
)
