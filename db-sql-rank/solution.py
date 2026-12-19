select 
  name, 
  region, 
  age,
  Rank() over(partition by region order by age desc) as age_rank 
  from users;
