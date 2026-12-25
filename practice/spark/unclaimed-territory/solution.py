df = spark.table("orders")

result = (
        df
          .filter(F.col("region").isNotNull())
          .groupBy("region")
          .agg(
            F.sum(F.col("profit")).alias("total_profit"),
            F.count(F.col("order_id")).alias("order_count")
          )
          .orderBy(F.col("total_profit").desc())
)
