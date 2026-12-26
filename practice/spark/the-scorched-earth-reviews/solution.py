from pyspark.sql import functions as F

(
    spark.read.table("products")
    .filter(F.col("rating") == 1)
    .select(
      "product_name",
      "rating"
    )
)
