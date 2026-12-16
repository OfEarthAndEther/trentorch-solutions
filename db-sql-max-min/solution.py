-- now even when i have corrected it it would not be reflected in the run 
SELECT category,
       MAX(price) AS max_price,
       MIN(price) AS min_price
FROM products
GROUP BY category;
