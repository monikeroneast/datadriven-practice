SELECT content_type,
       AVG(watch_seconds) AS avg_watch_time
FROM content_views AS cv
INNER JOIN content_items AS ci
  ON cv.content_id = ci.content_id
GROUP BY content_type
ORDER BY content_type;
