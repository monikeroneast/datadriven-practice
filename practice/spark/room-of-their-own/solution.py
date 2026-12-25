repos = spark.table("repo_commits")
builds = spark.table("ci_builds")

#result = builds.select("trigger").distinct()
qualifying_repos = (
        builds
            .filter(F.col("trigger") != "pull_request")
            .select("repo_name")
            .distinct()     
)

window_standing = Window.orderBy(F.col("commit_count").desc())
result = (
        repos
            .join(qualifying_repos, on = "repo_name", how = "inner")
            .groupBy("repo_name")
            .agg(
              F.count(F.col("commit_id")).alias("commit_count") 
            )
            .withColumn("standing", 
                  F.rank().over(window_standing)
            )
            .orderBy(F.col("commit_count").desc(), F.col("repo_name"))
            .limit(4) 
)
