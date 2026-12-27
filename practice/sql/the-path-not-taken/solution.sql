SELECT user_id
FROM page_views
GROUP BY user_id
HAVING
      MIN(CASE WHEN page_url = "new_editor" THEN viewed_at END) IS NOT NULL
      AND
      (
      MIN(CASE WHEN page_url = "classic_editor" THEN viewed_at END) >
      MIN(CASE WHEN page_url = "new_editor" THEN viewed_at END) OR
      MIN(CASE WHEN page_url = "classic_editor" THEN viewed_at END) IS NULL
      )
ORDER BY user_id;
