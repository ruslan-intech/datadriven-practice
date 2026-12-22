from pyspark.sql import functions as F
from pyspark.sql import Window

df_repo_commits = spark.read.table("repo_commits")

w = Window.orderBy(F.desc(F.sum("added")))

(
  df_repo_commits
  .groupBy("repo_name")
  .agg(
    F.sum("added").alias("added"),
    F.dense_rank().over(w).alias("rank")
  )
)
