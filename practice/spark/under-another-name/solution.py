costs_df = spark.table("cost_allocs")

result = (costs_df
            .groupBy(col("team_name"))
            .agg(
              sum(col("amount")).alias("total_costs")
        )
            .orderBy(col("total_costs").desc())
          
)
