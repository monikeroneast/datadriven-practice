apis_df = spark.table("api_calls")

result = (apis_df
            .groupBy(col("endpoint"))
            .agg(
              max(col("latency")).alias("max_latency")
        )   .orderBy(col("max_latency").desc())
            .limit(3)
)
