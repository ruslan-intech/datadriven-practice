from pyspark.sql import functions as F

df_no_trans = (
  spark.read.table("products")
  .select("product_id")
  .subtract(
    spark.read.table("transactions")
    .select("product_id")
  )
)

(
  df_no_trans
  .join(spark.read.table("products"), "product_id")
  .select("product_id", "product_name", "category")
)
