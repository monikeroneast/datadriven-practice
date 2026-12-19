SELECT flag_id,
       flag_name,
       enabled,
       rollout,
       owner,
       created,
       updated
FROM feat_flags
WHERE enabled = 0;
