SELECT COUNT(*) AS q2_volume
FROM search_queries
WHERE query_time >= '2026-04-01'
  AND query_time < '2026-07-01'
