df = spark.table("page_views")

result = (
        df
          .groupBy("user_id")
          .agg(
            F.min(
                  F.when(F.col("page_url") == "classic_editor", F.col("viewed_at"))
              ).alias("earliest_classic"),
            F.min(
                  F.when(F.col("page_url") == "new_editor", F.col("viewed_at"))
              ).alias("earliest_new")
          ) 
          .filter(
                  (F.col("earliest_new").isNotNull()) &
                  (
                    (F.col("earliest_classic") > F.col("earliest_new")) |
                    F.col("earliest_classic").isNull()
                  )
          )
        .select("user_id")
        .distinct()
        .orderBy(F.col("user_id"))
)
