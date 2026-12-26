from pyspark.sql import functions as F

df_pod_assignments = spark.read.table("pod_assignments")
df_infra_nodes = spark.read.table("infra_nodes")

(
    df_pod_assignments
    .where(F.lower("svc_name").isin(['payment-api', 'gateway', 'auth-svc']))
    .join(df_infra_nodes, "node_id")
    .groupBy("region")
    .agg(F.avg("cpu_pct").alias("avg_cpu"))
)
