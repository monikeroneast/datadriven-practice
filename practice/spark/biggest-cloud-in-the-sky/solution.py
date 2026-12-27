df = spark.table("cloud_costs")

result = (
        df
          .orderBy(F.col("amount").desc(), F.col("svc_name"))
          .select("svc_name", "amount")
          .limit(1)       
)
