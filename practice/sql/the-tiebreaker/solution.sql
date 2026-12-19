SELECT user_id,
       email,
       signup_date, 
       account_status,
       age_bucket
FROM users
ORDER BY account_status, age_bucket DESC;
