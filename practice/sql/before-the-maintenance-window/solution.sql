SELECT node_id,
       hostname,
       region,
       node_type,
       cpu_pct,
       mem_pct,
       status
FROM infra_nodes
WHERE region IN ("us-east-1", "us-west-2", "eu-west-1");
