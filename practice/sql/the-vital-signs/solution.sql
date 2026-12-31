SELECT LOWER(status) AS status,
       COUNT(DISTINCT check_id) AS check_count
FROM svc_health
WHERE LOWER(svc_name) = "auth-svc"
GROUP BY LOWER(status)
ORDER BY status;
