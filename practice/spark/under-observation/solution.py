from pyspark.sql import functions as F

result = (
    deploy_logs
    .join(svc_health, on="svc_name", how="left_semi")
    .groupBy("svc_name")
    .agg(
        F.sum(F.when(F.year("deploy_at") == 2025, 1).otherwise(0)).alias("cnt_2025"),
        F.sum(F.when(F.year("deploy_at") == 2026, 1).otherwise(0)).alias("cnt_2026"),
    )
    .select(
        "svc_name",
        (F.col("cnt_2026") - F.col("cnt_2025")).alias("deploy_growth"),
    )
    .orderBy(F.col("deploy_growth").desc(), F.col("svc_name"))
    .limit(1)
)
