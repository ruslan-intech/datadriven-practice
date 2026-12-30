from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("task_name").orderBy("logical_date")

(
  spark.read.table("pipeline_runs")
  .filter(F.col("run_state").isin(['success', 'skipped']))
  .groupBy("task_name", "logical_date")
  .agg(F.lag("logical_date").over(w).alias("prev_date"))
  .filter(F.date_diff("logical_date", "prev_date") > 1)
  .select("task_name", "logical_date")
 )
