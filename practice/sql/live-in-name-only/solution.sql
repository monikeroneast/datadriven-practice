SELECT mdl_name, 
       COUNT(version) AS live_registrations
FROM ml_models
WHERE status = "deployed"
GROUP BY mdl_name
HAVING live_registrations >= 1;
