usrs = spark.table("users")
txns = spark.table("transactions")

result = (
        txns
          .join(usrs, on = "user_id", how = "inner")
          .withColumn(
            "signup_year",
            F.year(F.col("signup_date"))
          )
          .withColumn(
            "txn_year",
            F.year(F.col("transaction_date"))
          )
          .groupBy("signup_year")
          .agg(
            F.round(F.sum(F.when(F.col("signup_year") == F.col("txn_year"), 1)
                         .otherwise(0)) * 100.0/ F.count(F.col("transaction_id")), 2)
                  .alias("same_year_pct")
          )
          .orderBy(F.col("signup_year"))      
)
