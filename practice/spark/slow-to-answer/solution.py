df = spark.table("svc_health")

window_latency = Window.partitionBy("svc_name")
                       .orderBy("checked", "latency")
                       .rowsBetween(-6, 0)
result = (
        df
          .withColumn(
            "rolling_avg",
            F.avg("latency").over(window_latency)
          )
          .select("svc_name", "checked", "latency", "rolling_avg")
          .orderBy("svc_name", "checked")
)
