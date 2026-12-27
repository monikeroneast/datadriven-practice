df = spark.table("feat_flags")

result = (
        df
          .filter(
                    (F.col("enabled") == 1) & 
                    (F.col("owner") == "platform")
        )
          .orderBy(F.col("flag_id"))
)
