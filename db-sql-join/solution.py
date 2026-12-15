SELECT orders.user_id, orders.product, users.name from orders INNER JOIN users on orders.user_id == users.id;
