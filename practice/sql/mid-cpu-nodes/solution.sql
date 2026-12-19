SELECT node_id,
       hostname, 
       region,
       node_type, 
       cpu_pct, 
       mem_pct,
       status
FROM infra_nodes
WHERE cpu_pct BETWEEN 40 AND 80;
  -- cpu_pct >= 40 AND cpu_pct <= 80; --
