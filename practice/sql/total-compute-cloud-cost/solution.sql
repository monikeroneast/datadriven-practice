SELECT SUM(amount) AS total_spend
FROM cloud_costs
WHERE svc_name = "EC2";
