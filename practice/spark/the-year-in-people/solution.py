df = spark.table("employee_metrics")

result = (
        df
          .filter(F.col("fiscal_year") == 2025)
          .select("metric_id", "department", "metric_name", "metric_value", "fiscal_quarter")
          .orderBy(F.col("metric_id"))
)
