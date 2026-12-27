df = spark.table("ml_models")

result = (
        df
         .select("model_id", "mdl_name", "accuracy")
         .orderBy(F.col("accuracy").desc(), F.col("model_id"))
         .limit(10)
)
