SELECT
  name,
  age,
  row_number() over(order by age) as row_num
from users;
