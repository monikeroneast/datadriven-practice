costs_df = spark.table("cloud_costs")

result = (costs_df
            .groupBy(col("region"))
            .agg(
              min(col("amount")).alias("min_cost")
            )
)
