df = spark.table("transactions")

window_purchase = Window.partitionBy("user_id")
                        .orderBy("transaction_date", "total_amount")
                        .rowsBetween(-6, 0)
result = (
      df
        .withColumn(
          "rolling_sum",
          F.sum("total_amount")
           .over(window_purchase)
        )
        .select("user_id", "transaction_date", "total_amount", "rolling_sum")
        .orderBy("user_id", "transaction_date", "total_amount")
)
