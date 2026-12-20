emp_metrics_df = spark.table("employee_metrics")

result = (emp_metrics_df
            .filter(col("department").isin(["Engineering", "Marketing"]))
            .groupBy(col("department"))
            .agg(
              max(col("metric_value")).alias("max_mvalue")
        )
            .agg(
              (max(col("max_mvalue")) - min(col("max_mvalue"))).alias("absolute_difference")
        )
)
