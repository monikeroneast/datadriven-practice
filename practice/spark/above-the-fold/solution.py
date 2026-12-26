df = spark.table("search_queries")

result = (
      df
        .withColumn(
          "rating",
          F.when(F.col("clicked_result").isNull(), F.lit(1))
           .when(F.col("clicked_result") <= 3, F.lit(3))
           .otherwise(F.lit(2))
        )
        .select("query_id", "rating")
        .orderBy(F.col("rating").desc())   
)
