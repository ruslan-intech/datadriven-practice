from pyspark.sql import functions as F

(
  spark.read.table("users")
  .filter(F.date_format("signup_date", 'yyyy-MM') == '2025-02')
  .select(
    "user_id",	
    "username",
    "email",	
    "signup_date",	
    "account_status",	
    "age_bucket"
  )
 )
