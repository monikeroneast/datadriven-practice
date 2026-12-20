SELECT DISTINCT region,
       COUNT(*) AS total_nodes,
       COUNT(DISTINCT hostname) AS unique_hostnames
FROM infra_nodes
GROUP BY region
ORDER BY total_nodes DESC;
