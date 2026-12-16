from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.orderBy(F.desc(F.count("reply_to")))

df_chat_msgs = (
    spark.read.table("chat_msgs")
    .groupBy("sender_id")
    .agg(
        F.dense_rank().over(w).alias("standing"),
        F.count("reply_to").alias("reply_count")
    )
    .orderBy("standing", F.desc("sender_id"))
    .select("standing", "sender_id", "reply_count")
)
