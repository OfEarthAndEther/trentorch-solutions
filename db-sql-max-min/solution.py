select category, Max(price) as max_price, Min(price) as min_price from products group by category;
