df = spark.table("transactions")
#filter for 13-08-2026
dated = (
          df
            .filter(F.col("transaction_date") >= '2026-08-13')
)
metrics = (
        dated
          .groupBy("user_id")
          .agg(
            F.count("*").alias("purchases"),
            F.avg(F.col("total_amount")).alias("avg_spend")
          )
)
#users with 2 or more transactions
avg_txn = (
        metrics
            .filter(F.col("purchases") >= 2)
            .orderBy(F.col("avg_spend").desc())
            .limit(3)
)
