df = spark.table("event_data")



result = (
        df
        .withColumn(
                "day_of_week",
                F.dayofweek(F.col("event_timestamp")) - 1
        )
        .filter(F.col("day_of_week").isin([0, 1, 6])) #0 is a Sunday, 1, is a Monday n 6 is a Saturday
        .groupBy("day_of_week")
        .agg(
          F.count(F.col("day_of_week")).alias("event_count")
        )
        .orderBy(F.col("day_of_week"))
)
