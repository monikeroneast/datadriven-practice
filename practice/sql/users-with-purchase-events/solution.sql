SELECT DISTINCT event.user_id AS user_id
FROM users u
INNER JOIN event_data event
  ON u.user_id = event.user_id
WHERE event_type = "purchase"
ORDER BY event.user_id;
