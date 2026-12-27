from pyspark.sql import functions as F

(
  spark.read.table("users")
  .join(spark.read.table("transactions"), "user_id")
  .join(spark.read.table("user_sessions"), "user_id")
  .select("username").dropDuplicates(["username"])
  .orderBy("username")
)
