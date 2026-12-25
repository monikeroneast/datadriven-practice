prods = spark.table("products")
txns = spark.table("transactions")

txns_summary = (
        txns
          .groupBy("product_id")
          .agg(
            F.count(F.col("transaction_id")).alias("transaction_count")
          )
)

result = (
        prods
          .join(txns_summary, on = "product_id", how = "inner")
          .select("product_name", "transaction_count")
          .orderBy(F.col("product_name"))
)
