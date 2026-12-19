SELECT call_id,
       endpoint,
       method,
       status,
       latency,
       user_id,call_time,
       err_msg
FROM api_calls
WHERE latency <= 50
ORDER BY latency;
