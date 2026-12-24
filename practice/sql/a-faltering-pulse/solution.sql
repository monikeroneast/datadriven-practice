SELECT check_id,
       svc_name, 
       status, 
       latency,
       uptime, 
       checked,
       region
FROM svc_health
WHERE svc_name = "auth-svc";
