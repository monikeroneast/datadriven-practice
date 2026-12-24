build_df = spark.table("ci_builds")

summary = (build_df
            .groupby(col("repo_name"))
            .agg(
              avg(col("dur_secs")).alias("avg_duration")
            )
        )
