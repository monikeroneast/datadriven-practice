SELECT device_type,
      COUNT(session_id) AS session_count
FROM user_sessions AS usrs
JOIN devices AS dev
ON usrs.device_id = dev.device_id
GROUP BY device_type
ORDER BY session_count DESC
LIMIT 1;
