df = spark.table("user_sessions")

summary = (
        df
          .groupBy("user_id")
          .agg(
            F.min(F.to_date("session_start")).alias("first_session_date")
          )
          
)

result = (
      summary
          .groupBy("first_session_date")
          .agg(
              F.countDistinct("user_id").alias("new_user_count"),
          )
          .orderBy(F.col("first_session_date"))
)
