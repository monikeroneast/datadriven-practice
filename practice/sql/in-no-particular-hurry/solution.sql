SELECT endpoint,
       COUNT(call_id) AS call_count,
       AVG(latency) AS avg_latency,
       DENSE_RANK() OVER (ORDER BY AVG(latency) DESC) AS position
FROM api_calls
GROUP BY endpoint
ORDER BY avg_latency DESC;
