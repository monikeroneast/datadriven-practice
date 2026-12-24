df = spark.table("user_sessions")

#average no. of sessions/ user
#total session count
session_count_df = (
      df
        .groupBy("user_id")
        .agg(
          F.count("*").alias("session_count")
      )
)

avg_session_count = (
            session_count_df
                  .select(F.avg(F.col("session_count")))
)

result = (
      session_count_df
          .filter(F.col("session_count") > avg_session_count)
          .orderBy(F.col("session_count").desc(), F.col("user_id"))
)
