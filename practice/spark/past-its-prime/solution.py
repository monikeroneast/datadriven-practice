df = spark.table("transactions")

thres_date = F.lit("2026-09-17").cast("date")
result = (
        df
          .agg(
            F.sum(F.when(F.col("transaction_date") >= F.date_sub(thres_date,30), 1)
                   .otherwise(0)
              ).alias("last_30"),
            F.sum(F.when(F.col("transaction_date") >= F.date_sub(thres_date, 180), 1)
                   .otherwise(0)
              ).alias("last_180"),
            F.count(F.col("transaction_id")).alias("all_time")
          )
)
