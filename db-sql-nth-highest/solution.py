-- -- method 1 : without nested loops
-- select distinct age from users order by age desc limit 1 offset 1;

-- method 2 : nested logic
select max(distinct age) as age from users where age != (select max(distinct age) from users);
