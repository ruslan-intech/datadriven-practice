from pyspark.sql import functions as F

df_employee_metrics = spark.read.table("employee_metrics")

(
  df_employee_metrics
  .groupBy("department")
  .agg((F.max("metric_value") - F.min("metric_value")).alias("metric_spread"))
  .orderBy("department")
)
