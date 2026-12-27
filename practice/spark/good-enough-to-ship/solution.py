df = spark.table("ml_models")

result = (
        df
          .filter(F.col("accuracy") >= .90)
          .orderBy(F.col("accuracy").desc())  
)
