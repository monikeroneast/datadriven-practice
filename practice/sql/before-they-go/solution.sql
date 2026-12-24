-- FIND AVG --
WITH avg_session AS (
      SELECT user_id, 
             AVG(session_duration_sec) AS avg_ses
      FROM user_sessions
      WHERE user_id = 197
      )

SELECT 197 AS user_id,
       content.content_id, 
       content.duration_seconds
FROM content_items content
CROSS JOIN avg_session avg_s
WHERE content.duration_seconds <= avg_s.avg_ses
ORDER BY content.content_id;
