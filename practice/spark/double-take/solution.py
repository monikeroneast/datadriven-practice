df = spark.table("dq_checks")

w_order = Window.orderBy(F.col("duplicate_count").desc())
w_total = Window.partitionBy()

summary = (
        df
          .groupBy("tbl_name", "col_name")
          .agg(
            F.count("*").alias("duplicate_count")
          )
          .filter(F.col("duplicate_count") > 1)
          .withColumn(
            "dup_rank",
            F.rank().over(w_order)
          )
          .withColumn(
            "pct_of_dups", 
            F.round(F.col("duplicate_count") * 100.0/ F.sum("duplicate_count")
            .over(w_total), 2)
            )
          .orderBy(F.col("duplicate_count").desc())
)
