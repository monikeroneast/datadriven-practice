df = spark.table("alert_events")

result = (
        df
          .filter(
              (F.year(F.col("fired_at")) == 2026) &
              ((F.lower(F.col("severity")) == "high") | 
               (F.lower(F.col("severity")) == "critical"))
        )
)
