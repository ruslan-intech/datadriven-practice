from pyspark.sql import functions as F

df_dq_checks = spark.read.table("dq_checks")

df_out = (
  df_dq_checks
  .filter((F.col("severity") == "low") & (F.year("run_at") == 2026))
  .agg(F.count("*").alias("low_severity_count"))

  )
