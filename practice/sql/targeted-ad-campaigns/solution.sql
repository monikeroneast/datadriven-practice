SELECT impression_id, 
       user_id,
       ad_campaign, 
       impression_time,
       clicked,
       revenue
FROM ad_impressions
WHERE clicked = 1
  AND ad_campaign IN ("RETARGETING_CART", "BRAND_AWARENESS_Q1");
