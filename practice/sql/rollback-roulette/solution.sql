SELECT LOWER(COUNT(status)) AS failed_deployments
FROM deploy_logs
WHERE status = "failed";
