from pyspark.sql import functions as F

(
    spark.read.table("cost_allocs")
    .filter(F.lower("team_name").isin([
        'data-eng',
        'backend',
        'devops',
        'platform'
    ]))
    .select(
      F.sum("amount").alias("total_amount")
    )
)
