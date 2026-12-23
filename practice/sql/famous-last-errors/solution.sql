SELECT message
FROM err_tracks
WHERE svc_name = "payment-api"
GROUP BY message
HAVING COUNT(*) > 3;
