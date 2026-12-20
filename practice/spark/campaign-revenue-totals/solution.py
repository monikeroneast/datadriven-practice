ads_df = spark.table("ad_impressions")

result = (ads_df
            .groupBy(col("ad_campaign"))
            .agg(
              sum(col("revenue")).alias("total_revenue")
            )
)
