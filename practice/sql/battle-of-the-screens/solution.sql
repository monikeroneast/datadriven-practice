SELECT d.device_type,
       COUNT(*) AS session_count
FROM user_sessions AS us
INNER JOIN devices AS d
  ON us.device_id = d.device_id
GROUP BY d.device_type
ORDER BY session_count DESC;
