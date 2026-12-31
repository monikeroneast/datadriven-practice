--user session secs--
WITH usr_seconds AS (SELECT user_id, 
                            SUM(session_duration_sec) AS session_seconds
                     FROM user_sessions
                     GROUP BY user_id
              ),
--page view secs--
view_seconds AS (SELECT user_id,
                      SUM(dur_ms)/1000.0 AS viewing_seconds
                FROM page_views
                GROUP BY user_id
              )

SELECT sessions.user_id,
       sessions.session_seconds,
       views.viewing_seconds
FROM usr_seconds AS sessions
INNER JOIN view_seconds AS views
ON sessions.user_id = views.user_id
