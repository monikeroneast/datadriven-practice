SELECT node_id,
       hostname,
       region,
       node_type, 
       cpu_pct,
       mem_pct,
       status
FROM infra_nodes
WHERE region IN ("eu-west-1", "eu-central-1")
  AND cpu_pct > 70;
