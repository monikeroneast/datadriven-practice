df = spark.table("user_sessions")

#average no. of sessions/ user
#total session count
session_count_df = (
      df
        .groupBy("user_id")
        .agg(
          F.count("*").alias("total_sessions")
      )
)

avg_session_count = (
            session_count_df
                  .select(F.avg(F.col("total_sessions")))
)

result = (
      session_count_df
          .filter(F.col("total_sessions") > avg_session_count)
          .orderBy(F.col("total_sessions").desc(), F.col("user_id"))
)
