SELECT product_name,
       category,
       price,
       in_stock
FROM products
WHERE price IS NOT NULL 
  AND in_stock = 1
ORDER BY price
LIMIT 5;
