df = spark.table("api_tokens")

thres_date = F.lit("2025-07-01").cast("date")

result = (
        df
          .filter(
                (F.col("issued") < thres_date) &
                ((F.col("expires") >= thres_date) | (F.col("expires").isNull()))
        )
        .select("owner_id")
        .distinct()
        .orderBy(F.col("owner_id"))
)
