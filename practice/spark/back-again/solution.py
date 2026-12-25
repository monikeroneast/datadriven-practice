usrs = spark.table("users")
txns = spark.table("transactions")

completed_txns = (
        txns
          .filter(F.col("total_amount") > 0)
          .groupBy("user_id")
          .agg(
              F.count(F.col("transaction_id")).alias("txn_count")
          )
)

window_tier = Window.orderBy(F.col("txn_count").desc())

result = (
        usrs
          .join(completed_txns, on = "user_id", how = "inner")
          .withColumn(
                "tier", 
                F.dense_rank().over(window_tier)
          )
          .select("username", "txn_count", "tier")
          .filter(F.col("tier") <= 2)
)
