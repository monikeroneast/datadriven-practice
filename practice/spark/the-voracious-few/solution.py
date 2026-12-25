txns = spark.table("transactions")
prods = spark.table("products")

books = (
        prods
          .filter(F.col("category") == "Books")
)

result = (
        txns
          .filter(F.year(F.col("transaction_date")) == 2026)
          .join(books, on = "product_id", how = "inner")
          .groupBy("user_id")
          .agg(
             F.sum(F.col("quantity")).alias("books_bought")
          )
          .orderBy(F.col("books_bought").desc(), F.col("user_id"))
          .limit(2)
)
