df = spark.table("employee_metrics")

#result = df.select("metric_name").distinct()

result = (
  df
    .filter(F.col("metric_name") == "satisfaction_score")
    .groupBy("fiscal_year")
    .agg(
      F.max(F.col("metric_value")).alias("max_score"),
      F.min(F.col("metric_value")).alias("min_score"),
      F.count(F.col("*")).alias("measurement_count")
    )
)
