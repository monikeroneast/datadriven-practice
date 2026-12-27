df = spark.table("batch_jobs")

result = (
        df
          .orderBy(F.col("job_id").desc())
          .limit(5)
)
