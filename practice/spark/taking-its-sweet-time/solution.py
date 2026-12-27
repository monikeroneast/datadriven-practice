df = spark.table("data_pipes")

result = (
        df
          .orderBy(F.col("dur_secs").desc())
          .select("pipe_name")
          .limit(1)
)
