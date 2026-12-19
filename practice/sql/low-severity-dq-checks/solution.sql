SELECT check_id,
       tbl_name,
       col_name,
       rule,
       passed,
       fail_pct,
       run_at,
       severity
FROM dq_checks
WHERE severity = "low";
