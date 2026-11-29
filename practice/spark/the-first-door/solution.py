from pyspark.sql import functions as F
from pyspark.sql import Window

df_app_event_deliveries = spark.read.table("app_event_deliveries")

w = Window.partitionBy("user_id").orderBy("event_ts")

out = (
  df_app_event_deliveries
  .filter(F.col("user_id").isNotNull())
  .withColumn("rn", 
      F.row_number().over(w)  
  )
  .filter(F.col("rn") == 1)
  .select("user_id", F.col("event_name").alias("first_event"))
)
