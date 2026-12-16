select count(distinct user_id) as customer_count from orders;
-- count(*) : if Null bhi count karna ho
-- count(koi column) : when non-null values chahiye
-- count(distinct koi col) : when distinct non-null values chahiye
