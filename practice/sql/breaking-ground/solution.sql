SELECT repo_name,
       MIN(built_at) AS first_build
FROM ci_builds
GROUP BY repo_name
ORDER BY first_build;
