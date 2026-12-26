df = spark.table("user_sessions")

result = (
        df
          .filter(
            (F.year(F.col("session_start")) == 2026) &
            (F.col("session_duration_sec") < 100)
          )
          .select("session_id", "user_id", "session_duration_sec")
          .orderBy(F.col("session_id"))
)
