calls_df = spark.table("api_calls")

result = (calls_df
            .groupBy(col("status"))
            .agg(
              avg(col("latency")).alias("avg_latency")
            )
            .orderBy(col("status"))
)
