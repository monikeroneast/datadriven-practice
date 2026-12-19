SELECT "inner_join" AS join_type,
       COUNT(*) AS row_count
FROM users u
INNER JOIN ad_impressions ads
  ON u.user_id = ads.user_id
UNION ALL
SELECT "left_join" AS join_type,
       COUNT(*) AS row_count
FROM users u
LEFT JOIN ad_impressions ads
  ON u.user_id = ads.user_id
UNION ALL
SELECT "full_outer_join" AS join_type,
    (SELECT COUNT(*) FROM users u LEFT JOIN ad_impressions ads ON u.user_id = ads.user_id)
    +
    (SELECT COUNT(*) FROM users u RIGHT JOIN ad_impressions ads ON u.user_id = ads.user_id WHERE 
    u.user_id IS NULL) AS row_count
ORDER BY row_count;
