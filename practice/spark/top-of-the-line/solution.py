df = spark.table("products")

result = (
      df
        .filter(
                (F.col("price").isNotNull()) & 
                (F.col("in_stock") == 1)
          )
        .select("product_name", "category", "price", "in_stock")
        .orderBy(F.col("price"))
        .limit(5)
)
