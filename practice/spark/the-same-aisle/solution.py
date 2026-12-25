txns = spark.table("transactions")
prods = spark.table("products")

#prods.select("category").distinct()

prods_cat = (
        prods
          .filter(F.col("category") == "Electronics")
)

result = (
        txns
          .join(prods_cat, on = "product_id", how = "inner")
          .groupBy("user_id")
          .agg(
            F.count(F.col("user_id")).alias("purchase_count")
          )
          .orderBy(F.col("purchase_count").desc())
)
