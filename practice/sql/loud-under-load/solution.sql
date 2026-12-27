WITH pods_summary AS (
    SELECT 
        svc_name,
        COUNT(assignment_id) AS assignment_count
    FROM pod_assignments
    GROUP BY svc_name
),
alerts_summary AS (
    SELECT 
        svc_name,
        COUNT(alert_id) AS alert_count
    FROM alert_events
    GROUP BY svc_name
)
SELECT 
    p.svc_name,
    p.assignment_count,
    COALESCE(a.alert_count, 0) AS alert_count
FROM pods_summary p
LEFT JOIN alerts_summary a 
    ON p.svc_name = a.svc_name
ORDER BY p.svc_name;
