from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("owner_id").orderBy(F.desc("last_used"), F.desc("token_id"))

(
  spark.read.table("api_tokens")
  .withColumn("rn", F.row_number().over(w))
  .filter(F.col("rn") == 1)
 )
