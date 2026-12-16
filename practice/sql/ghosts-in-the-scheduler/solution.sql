SELECT COUNT(*) AS completed_without_end_count
FROM batch_jobs
WHERE YEAR(started) = 2024
  AND LOWER(status) = 'completed'
  AND ended IS NULL;
