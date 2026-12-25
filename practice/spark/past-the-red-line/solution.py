df = spark.table("infra_nodes")

summary = (
        df
          .filter((F.col("cpu_pct") > 90) | (F.col("mem_pct") > 85))
          .select("hostname", "region", "node_type")
          .distinct()
        
)
