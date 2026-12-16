select orders.id as order_id, users.name as name from users Right Join orders on users.id == orders.user_id;
