SELECT LOWER(TRIM(u.username)) AS username,
      u.account_status,
      u.signup_date, 
      session.session_start
FROM users u
LEFT JOIN user_sessions session
  ON u.user_id = session.user_id
ORDER BY LOWER(TRIM(u.username)), session_start;
