from pyspark.sql import functions as F

df_ci_builds = spark.read.table("ci_builds")

df_cte = (
  df_ci_builds
  .filter(F.col("status") == "success")
  .groupBy("repo_name")
  .agg(
    F.count("*").alias("success_count")
  )
  .orderBy(F.desc("success_count"))
)
