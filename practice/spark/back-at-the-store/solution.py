from pyspark.sql import functions as F

(
  spark.read.table("user_sessions")
  .select((F.count("*") / F.countDistinct("user_id")).alias("user_count"))
 )
