sessions_df = spark.table("user_sessions")

result = (sessions_df
            .groupBy(col("user_id"))
            .agg(
               max(col("session_start")).alias("latest_session_start")
              )
            .orderBy(col("user_id"), col("latest_session_start").desc())
)
