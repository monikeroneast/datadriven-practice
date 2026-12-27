SELECT usr.user_id,
       usr.username,
       COALESCE(COUNT(sessions.session_id), 0) AS session_count,
       MAX(sessions.session_duration_sec) AS longest_session_sec
FROM users AS usr
LEFT JOIN user_sessions AS sessions
      ON usr.user_id = sessions.user_id
GROUP BY usr.user_id;
