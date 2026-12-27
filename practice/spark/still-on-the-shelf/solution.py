df = spark.table("products")

result = (
        df
          .filter(
                  (F.lower(F.col("category")) == "electronics") &
                  (F.col("in_stock") == 1)
        )
        .select("product_id")
        .orderBy(F.col("product_id").desc())
)
