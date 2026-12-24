builds_df = spark.table("ci_builds")

result = (builds_df
            .groupBy(col("repo_name"))
            .agg(
                min(col("built_at")).alias("first_build_date")      
        )          
)
