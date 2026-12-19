SELECT impression_id,
       user_id,
       ad_campaign,
       impression_time,
       clicked,
       revenue
FROM ad_impressions
WHERE clicked = True;
