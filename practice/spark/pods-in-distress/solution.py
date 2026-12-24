from pyspark.sql import functions as F

(
  spark.read.table("k8s_pods")
  .filter(F.col("status").isin(["Error", "CrashLoopBackOff"]))
  .groupBy("nspace")
  .agg(F.count("*").alias("failing_pods"))
  .filter(F.col("failing_pods") > 12)
)
