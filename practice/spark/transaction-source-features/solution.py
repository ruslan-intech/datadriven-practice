from pyspark.sql import functions as F

df_ml_features = spark.read.table("ml_features")

(
  df_ml_features
  .filter((F.col("source") == "user_sessions") & (F.col("avg_val").isNull()))
  .select("feat_name")
  .distinct()
  .orderBy("feat_name")
)
