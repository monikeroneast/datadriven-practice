usrs = spark.table("users")
txns = spark.table("transactions")

usrs_summary = (
      txns
        .groupBy("user_id")
        .agg(
          F.sum(F.col("total_amount")).alias("total_spend")
        )
)

result = (
      usrs
        .join(usrs_summary, on = "user_id", how = "inner")
        .groupBy("account_status")
        .agg(
          F.avg(F.col("total_spend")).alias("avg_total_spending")
        )  
)
