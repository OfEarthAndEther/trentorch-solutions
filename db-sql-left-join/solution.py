select users.id, users.name, count(orders.user_id) as order_count from users left join orders on users.id == orders.user_id group by users.id, users.name;
