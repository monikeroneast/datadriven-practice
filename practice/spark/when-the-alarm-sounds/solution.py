df = spark.table("alert_events")

result = (
        df
          .filter(
              (F.col("ack_by") != "alice") | 
              (F.col("ack_by").isNull())
        )
          .orderBy(F.col("fired_at"))
)
