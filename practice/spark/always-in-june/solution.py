df = spark.table("users")

result = (
        df
          .filter(F.month(F.col("signup_date").cast("timestamp")) == 6)
          .orderBy(F.col("user_id"))
)
