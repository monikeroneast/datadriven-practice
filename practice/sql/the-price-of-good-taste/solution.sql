SELECT usrs.username,
      ROUND(SUM(total_amount), 3) AS total_spend
FROM transactions AS txns
INNER JOIN products AS prod
  ON txns.product_id = prod.product_id
INNER JOIN users AS usrs
  ON txns.user_id = usrs.user_id
WHERE prod.rating >= 4.0
GROUP BY usrs.username
ORDER BY total_spend DESC;
