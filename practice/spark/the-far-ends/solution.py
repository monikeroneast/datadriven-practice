df = spark.table("employee_metrics")

result = (
          df
            .filter(
                ((F.col("metric_value") <= 30) | (F.col("metric_value") >= 60)) &
                (F.col("metric_name") == "headcount")
            )
            .orderBy(F.col("metric_value").desc())
)
