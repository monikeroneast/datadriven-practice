ab_df = spark.table("ab_results")

result = (ab_df
            .groupBy(col("variant"))
            .agg(
              avg(col("value")).alias("avg_value")
            )
            .orderBy(col("avg_value").desc())
            .limit(1)
)
