SELECT DISTINCT username
FROM users AS usrs
JOIN search_queries AS searches
ON usrs.user_id = searches.user_id
JOIN page_views AS views
ON usrs.user_id = views.user_id
JOIN transactions AS txns
ON usrs.user_id = txns.user_id
ORDER BY username;
