content_df = spark.table("content_items")
sessions_df = spark.table("user_sessions")

sample_usr_avg_df = (
  sessions_df
  .filter(F.col("user_id") == 197)
  .groupBy("user_id")
  .agg(F.avg("session_duration_sec").alias("avg_ses_dur_sec"))
)

result = (
  content_df
  .crossJoin(sample_usr_avg_df)
  .filter(F.col("duration_seconds") < F.col("avg_ses_dur_sec"))
  .select("user_id", "content_id", "duration_seconds")
  .orderBy(F.col("duration_seconds"))
)
