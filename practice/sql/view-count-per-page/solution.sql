SELECT LOWER(page_url) AS page_url,
       COUNT(*) AS view_count
FROM page_views
GROUP BY page_url
ORDER BY view_count DESC;
