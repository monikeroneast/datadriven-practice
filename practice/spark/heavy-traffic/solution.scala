df = spark.table("api_calls")

result = (
        df
          .withColumn(
            "endpoint",
            F.regexp_replace(F.trim(F.col("endpoint")), "/+$", "")
          )
          .groupBy("endpoint")
          .agg(
            F.count(F.col("call_id")).alias("total_calls"),
            F.round(F.avg(F.col("latency")), 2).alias("avg_latency"),
            F.sum(F.when(F.col("latency") > 500, 1)
             .otherwise(0)).alias("high_latency_count") 
          )
          .filter(F.col("total_calls") >= 80)
          .orderBy(F.col("endpoint"))
  
)
