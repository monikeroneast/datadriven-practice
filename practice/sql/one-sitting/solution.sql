WITH sample_usr_avg_session AS (
  SELECT user_id,
         AVG(session_duration_sec) AS avg_ses_dur_sec
  FROM user_sessions
  WHERE user_id = 197
  GROUP BY user_id
)

SELECT sample_usr_session.user_id,
       content.content_id,
       content.duration_seconds
FROM sample_usr_avg_session AS sample_usr_session
CROSS JOIN content_items AS content
WHERE content.duration_seconds < sample_usr_session.avg_ses_dur_sec
ORDER BY content.duration_seconds;
