SELECT user_id, count(id) as order_count from orders group by user_id;
