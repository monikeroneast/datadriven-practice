SELECT DISTINCT fiscal_year,
                fiscal_quarter
FROM employee_metrics
ORDER BY fiscal_year DESC, fiscal_quarter DESC
LIMIT 5;
