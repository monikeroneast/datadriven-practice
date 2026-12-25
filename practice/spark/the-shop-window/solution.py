prods = spark.table("products")
txns = spark.table("transactions")

txns_summary = (
        txns
          .groupBy("product_id")
          .agg(
            F.count(F.col("total_amount")).alias("product_count"),
            F.sum(F.col("total_amount")).alias("product_total"),
            F.avg(F.col("total_amount")).alias("product_avg")
          )
)

window_cat = Window.partitionBy("category")

result = (
        txns_summary
            .join(prods, on = "product_id", how = "inner")
            .withColumn(
                  "category_avg",
                  F.sum(F.col("product_total")).over(window_cat)/ F.sum(F.col("product_count")).over(window_cat)
            )
            .select("product_name", "product_avg", "category_avg")
            .filter(F.col("product_avg") > F.col("category_avg"))
)
