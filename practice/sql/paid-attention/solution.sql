SELECT 
    ad_campaign,
    EXTRACT(YEAR FROM impression_time)::INT AS impression_year,
    COUNT(DISTINCT user_id) AS unique_users
FROM ad_impressions
GROUP BY 
    ad_campaign, 
    EXTRACT(YEAR FROM impression_time)
HAVING SUM(revenue) > 5.0
ORDER BY 
    ad_campaign, 
    impression_year;
