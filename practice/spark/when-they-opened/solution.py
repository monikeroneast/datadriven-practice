df = spark.table("push_notifs")

result = (
        df
          .filter(F.col("opened") == True)
          .withColumn(
            "month",
            F.month(F.col("sent_at"))
          )
          .groupBy("month")
          .agg(
            F.count(F.col("*")).alias("opened_count")
          )
          .orderBy(F.col("opened_count").desc())
)
