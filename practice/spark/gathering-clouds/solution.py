df = spark.table("cloud_costs")

daily_df = (
        df
          .groupBy("bill_date")
          .agg(
            F.sum("amount").alias("daily_spend")
        )
)

window_daily = Window.orderBy()
                    .rowsBetween(Window.unboundedPreceding, Window.currentRow)
                     
result = (
        daily_df
          .withColumn(
            "cumulative_spend",
            F.sum("daily_spend").over(window_daily)
          )
          .select("bill_date", "daily_spend", "cumulative_spend")
)
