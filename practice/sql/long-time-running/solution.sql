SELECT pipe_name,
       MIN(start_at) AS first_run, 
       MAX(start_at) AS last_run,
       COUNT(DISTINCT DATE_FORMAT(start_at, "%Y-%m")) AS active_months
FROM data_pipes
GROUP BY pipe_name
HAVING COUNT(DATE_FORMAT(start_at, "%Y-%m")) >= 1;
