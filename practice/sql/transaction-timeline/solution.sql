SELECT u.username,
       MIN(t.transaction_date) AS first_purchase,
       MAX(t.transaction_date) AS latest_purchase,
       SUM(t.total_amount) AS lifetime_spend
FROM transactions AS t
INNER JOIN users AS u
  ON t.user_id = u.user_id
GROUP BY u.username
