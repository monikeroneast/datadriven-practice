SELECT content_id, 
       title,
       content_type,
       duration_seconds,
       creator_id,
       publish_date
FROM content_items
WHERE YEAR(publish_date) = 2026;
