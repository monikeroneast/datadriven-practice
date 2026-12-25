df = spark.table("user_sessions")

summary = (
        df
          .filter(F.col("session_duration_sec").isNotNull())
          .groupBy("user_id")
          .agg(
            F.avg(F.col("session_duration_sec")).alias("avg_duration"),
            F.count("*").alias("session_count"),
            F.max(F.col("session_duration_sec")).alias("longest")
          )
          .filter(F.col("session_count") >= 3)
          .orderBy(F.col("avg_duration").desc())

)
