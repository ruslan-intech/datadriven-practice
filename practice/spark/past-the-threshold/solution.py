from pyspark.sql import functions as F

df_user_sessions = spark.read.table("user_sessions")
df_users = spark.read.table("users")

(
  df_user_sessions
  .join(df_users, "user_id")
  .groupBy("user_id")
  .agg(F.count("*").alias("session_count"))
  .filter(F.col("session_count") > 3)
)
