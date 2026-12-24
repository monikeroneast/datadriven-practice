nodes_df = spark.table("infra_nodes")

summary = (nodes_df
            .groupBy(col("region"), col("node_type"))
            .agg(
              avg(col("cpu_pct")).alias("avg_cpu_pct"),
              avg(col("mem_pct")).alias("avg_mem_pct")
        )
)
