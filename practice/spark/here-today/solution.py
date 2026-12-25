df = spark.table("user_sessions")

summary = (
        df
          .groupBy(F.to_date("session_start").alias("session_date"))
          .agg(
            F.countDistinct("user_id").alias("dau")
          )
)
