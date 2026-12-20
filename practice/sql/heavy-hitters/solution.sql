WITH repo_details AS (
       SELECT repo_name,
              SUM(added) AS lines_added,
              COUNT(*) AS commit_count
       FROM repo_commits 
       GROUP BY repo_name
       )
SELECT details.repo_name,
       details.lines_added,
       details.commit_count
FROM repo_details details
INNER JOIN repo_details avg_total
GROUP BY details.repo_name, 
         details.lines_added,
         details.commit_count
HAVING details.lines_added > AVG(avg_total.lines_added)
ORDER BY details.lines_added DESC
