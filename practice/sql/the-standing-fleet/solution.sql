SELECT COUNT(DISTINCT hostname) AS unique_hosts 
FROM infra_nodes
WHERE status = "draining" or status = "offline";
