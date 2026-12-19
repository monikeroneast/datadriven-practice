SELECT product_id,
       product_name, 
       category, 
       price,
       rating,
       in_stock
FROM products
WHERE price > 100
ORDER BY price DESC;
