from pyspark.sql import functions as F

df_push_notifs_2fa = spark.read.table("push_notifs_2fa")

df_cte = (
  df_push_notifs_2fa
  .filter(F.col('status') == 'delivered')
  .groupBy('platform')
  .agg(
    F.count('*').alias('total'),
    F.sum(F.when(F.col("opened") == True, 1).otherwise(0)).alias('confirmation'),
    F.sum(F.when(F.col("opened") != True, 1).otherwise(0)).alias('ignored')
  )
  .select(
    "platform" 
    ,F.round(F.col('confirmation') * 1.0 / F.col('total'), 2).alias("confirmation_rate")
    ,F.round(F.col('ignored') * 1.0 / F.col('total'), 2).alias("ignored_rate"))
)
