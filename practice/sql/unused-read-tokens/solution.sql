SELECT COUNT(*) AS unused_read_token
FROM api_tokens
WHERE requests = 0
AND scope = "read";
