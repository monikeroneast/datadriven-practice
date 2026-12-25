df = spark.table("api_calls")

summary = (
        df
          .groupBy("endpoint")
          .agg(
            F.countDistinct(F.col("user_id")).alias("user_count")
          )
          .filter(F.col("user_count") > 60)
)
