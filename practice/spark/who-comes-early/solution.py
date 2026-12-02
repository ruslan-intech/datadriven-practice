from pyspark.sql import functions as F
from pyspark.sql import Window

df_users = spark.read.table("users")

df_cte = (
  df_users
  .filter(F.month("signup_date").between(1,7))
  .withColumn("signup_year_month", F.date_format("signup_date", '%yyyy-%MM'))
  .withColumn("signup_year", F.year("signup_date"))
  .groupBy("signup_year_month", "signup_year")
  .agg(F.count().alias("cnt_signups"))
)

df_out = (
  df_cte
  .groupBy("signup_year")
  .agg(F.round(F.sum("cnt_signups") * 1.0 / 7, 3).alias("avg_monthly_signups"))
)
