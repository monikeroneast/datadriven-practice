df = spark.table("transactions")

result = (
        df
          .filter(
            (F.col("transaction_date") >= "2026-08-13") &
            (F.col("transaction_date") <= F.date_add(F.lit("2026-08-13"), 30))
          )
          .groupBy("product_id")
          .agg(
            F.round(F.sum(F.col("total_amount")), 3).alias("total_sales")
          )
          .orderBy(F.col("total_sales").desc())
          .limit(3)
)
