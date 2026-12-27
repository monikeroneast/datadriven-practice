pods_df = spark.table("pod_assignments")
alerts_df = spark.table("alert_events")

pods_summary = (
        pods_df
            .groupBy("svc_name")
            .agg(
              F.count("assignment_id").alias("assignment_count")
              )
)
 
alerts_summary = (
        alerts_df
            .groupBy("svc_name")
            .agg(
              F.count("alert_id").alias("alert_count")
            )
)

result = (
        pods_summary
              .join(alerts_summary, on = "svc_name", how = "left")
              .select("svc_name", "assignment_count", 
                      F.coalesce(F.col("alert_count"), F.lit(0)).alias("alert_count")
              )
)
