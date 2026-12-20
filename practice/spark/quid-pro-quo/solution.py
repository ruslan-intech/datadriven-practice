from pyspark.sql import functions as F

df_code_reviews = spark.read.table("code_reviews")

df_cte = df_code_reviews.select(
  "repo_name",
  "reviewer"
).distinct()

(
  df_cte.alias("cr1")
  .join(
    df_cte.alias("cr2"), 
    ( F.col("cr2.repo_name") == F.col("cr1.repo_name") ) & 
    ( F.col("cr2.reviewer") > F.col("cr1.reviewer") )
  )
  .select(
    F.col("cr1.repo_name").alias("repo_name"), 
    F.col("cr1.reviewer").alias("first_engineer"), 
    F.col("cr2.reviewer").alias("second_engineer")
  )
  .orderBy("repo_name", "first_engineer", "second_engineer")
)
