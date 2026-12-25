df = spark.table("users")

summary = (
      df
        .filter(F.col("email").isNotNull())
        .groupBy("email")
        .agg(
          F.count(F.col("user_id")).alias("occurence_count"),
          F.min(F.col("signup_date")).alias("earliest_signup"),
          F.max(F.col("signup_date")).alias("latest_signup")
        )
        .filter(F.col("occurence_count") > 1) 
        .orderBy(F.col("occurence_count").desc())
)
