SELECT platform,
       COUNT(opened) AS opened_count
FROM push_notifs
WHERE sent_at >= "2026-01-01" AND sent_at < "2027-01-01"
AND LOWER(status) = "delivered"
AND opened = 1
GROUP BY platform
ORDER BY opened_count DESC;
