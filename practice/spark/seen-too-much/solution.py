df = spark.table("ad_impressions")

result = (
          df
          .filter(F.col("user_id").isNotNull())
          .groupBy("user_id", "ad_campaign")
          .agg(
            F.count(F.col("impression_id")).alias("camp_imps")
          )
          .groupBy("user_id")
          .agg(
            F.max(F.col("camp_imps")).alias("max_campaign_imps"),
            F.sum(F.col("camp_imps")).alias("total_camp_imps"),
            F.count(F.col("ad_campaign")).alias("total_ad_campigns")
          )
          .filter(
                (F.col("max_campaign_imps") >= 3) |
                (F.col("total_camp_imps") <= 5) & (F.col("total_ad_campigns") >=2)
          )
          .select("user_id")
                  
)
