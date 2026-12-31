SELECT COUNT(user_id) AS signup_count
FROM users
WHERE signup_date >= "2025-01-01" AND signup_date < "2026-01-01"
