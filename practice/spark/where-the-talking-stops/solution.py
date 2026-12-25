df = spark.table("chat_msgs")

summary = (
        df
          .groupBy("channel")
          .agg(
            F.count("*").alias("total_messages"),
            F.countDistinct("sender_id").alias("unique_senders"),
            F.round(F.avg(F.col("edited").cast("double")) * 100.0, 2).alias("edited_pct"),
            F.count(F.col("reply_to")).alias("reply_count")
          )
          .filter(F.col("reply_count") >= 1)
          .drop("reply_count")
          .orderBy(F.col("total_messages").desc())
)
