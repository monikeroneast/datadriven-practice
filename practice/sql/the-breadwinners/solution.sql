SELECT p.category,
       SUM(t.total_amount) AS total_revenue
FROM transactions AS t
INNER JOIN products AS p
  ON t.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;
