usrs = spark.table("users")
nodes = spark.table("infra_nodes")

nodes_summary = (
        nodes
          .filter(F.col("region") == "us-east-1")
          .withColumn(
            "load_state",
            F.when(F.col("cpu_pct") >= 50, F.lit("busy"))
             .otherwise(F.lit("idle"))
          )
          .select("hostname", "cpu_pct", "load_state")
          .orderBy(F.col("cpu_pct").desc())
)

act_usrs = (
        usrs
          .filter(F.col("account_status") == "active")
          .agg(
            F.count(F.col("user_id")).alias("active_users")
          )
)

result = (
        nodes_summary
            .join(act_usrs, how = "cross")        
)
