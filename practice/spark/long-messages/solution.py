from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy() # over

df_repo_commits = (
    spark.read.table("repo_commits")
    .withColumn("message", F.trim("message"))
    .filter(F.coalesce(F.col("message"), F.lit("")) != "")
    .withColumn("message_length", F.length("message"))
    .withColumn("avg_message_length", F.avg("message_length").over(w))
    .filter(
      (F.col("message_length") > F.col("avg_message_length")))
    .select(
        "author",	
        "message",
        "message_length"
    )
    .orderBy(F.desc("message_length"))
)
