SELECT log_id, 
       edge_loc,
       req_path,
       status,
       bytes,
       cache_hit,
       served_at
FROM cdn_logs
WHERE bytes < 5000
ORDER BY bytes;
