/* 
SELECT MAX(max_mvalue) - MIN(max_mvalue) AS absolute_difference
FROM (SELECT department,
             MAX(metric_value) AS max_mvalue
      FROM employee_metrics
      WHERE department IN ("engineering", "marketing")
      GROUP BY department
    ) AS dpt_mvalue 
*/

SELECT ABS(MAX(eng.metric_value) - MAX(mkt.metric_value)) AS absolute_difference
FROM employee_metrics eng
JOIN employee_metrics mkt
  ON eng.department = "engineering"
 AND mkt.department = "marketing"
