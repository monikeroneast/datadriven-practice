SELECT username,
       COUNT(*) AS session_count
FROM user_sessions AS us
INNER JOIN users AS u
  ON us.user_id = u.user_id
GROUP BY us.user_id
HAVING session_count >= 3
ORDER BY session_count DESC
