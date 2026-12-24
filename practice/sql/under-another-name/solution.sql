SELECT team_name AS team_name,
       SUM(amount) AS total_costs
FROM cost_allocs
GROUP BY CAST(team_name AS BINARY)
ORDER BY total_costs DESC;
