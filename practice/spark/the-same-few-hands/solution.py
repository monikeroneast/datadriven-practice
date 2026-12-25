df = spark.table("payments")
df_merchants = spark.table("merchants")

summary = (
      df
        .join(df_merchants, on = "merchant_id")
        .groupBy("channel_risk")
        .agg(
          F.sum(F.col("amount")).alias("total_sales"),
          F.countDistinct(F.col("merchant_id")).alias("unique_merchants")
        )
        .orderBy(F.col("total_sales").desc(), F.col("channel_risk"))
)
