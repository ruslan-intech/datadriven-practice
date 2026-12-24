from pyspark.sql import functions as F
from pyspark.sql import Window

w = Window.partitionBy("category").orderBy(F.desc("price"))

(
  spark.read.table("products")
  .filter(F.col("price").isNotNull())
  .select(
    "product_name",
    "category",
    "price",
    F.dense_rank().over(w).alias("position")
  )
)
