SELECT users.name AS user_name,
       products.name AS product_name,
       orders.quantity
FROM orders
JOIN users    ON orders.user_id    = users.id
JOIN products ON orders.product_id = products.id;
