select id, name, age from users where age > (select Avg(age) from users);
