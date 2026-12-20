SELECT
month,
revenue,
LAG(revenue) over(order by month) as prev_revenue
from monthly_sales;
