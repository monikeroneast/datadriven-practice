SELECT device_type,
       COUNT(device_type) AS chrome_users
FROM devices
WHERE LOWER(browser) = "chrome"
GROUP BY device_type
HAVING chrome_users >= 6;
