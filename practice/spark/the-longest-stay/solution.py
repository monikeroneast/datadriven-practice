usrs_df = spark.table("users")
session_df = spark.table("user_sessions")

session_summary = (
        session_df
            .groupBy("user_id")
            .agg(
              F.count("session_id").alias("session_count"),
              F.max("session_duration_sec").alias("longest_session_sec")
            )
)

result = (
      usrs_df
          .join(session_summary, on = "user_id", how = "left")
          .select("user_id", "username", 
                  F.coalesce(F.col("session_count"), F.lit(0)).alias("session_count"), 
                 "longest_session_sec")
)
