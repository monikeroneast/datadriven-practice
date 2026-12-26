df = spark.table("err_tracks")

result = (
        df
          .filter(F.month(F.col("first_at")).isin([1, 2, 3, 4, 5, 6]))
          .groupBy("svc_name")
          .agg(
            F.max(F.col("count")).alias("max_error_count")
          )
          .orderBy(F.col("max_error_count").desc())
)
