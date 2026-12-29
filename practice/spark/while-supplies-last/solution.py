from pyspark.sql import functions as F

(
  spark.read.table("transactions")
  .join(spark.read.table("products"), "product_id")
  .filter(F.col("in_stock") == True)
  .groupBy("category")
  .agg(
    F.countDistinct("product_id").alias("products_sold"),
    F.sum("total_amount").alias("total_revenue")
  )
  .orderBy(F.desc("total_revenue"))
 )
