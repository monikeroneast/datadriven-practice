SELECT COUNT(*) AS repeat_searcher_count
FROM (SELECT user_id 
      FROM search_queries
      WHERE YEAR(query_time) >= "2026-01-01" AND YEAR(query_time) < "2027-01-01"
      GROUP BY user_id
      HAVING COUNT(*) > 1
) AS repeat_users;
