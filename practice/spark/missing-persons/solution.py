df = spark.table("users")

result = (
        df
          .filter(
            (F.lower(F.col("account_status")) != "active") &
            (F.col("email").isNull() | F.col("age_bucket").isNull())
        )
        .select("user_id", F.year(F.col("signup_date")).alias("signup_year"))
)
