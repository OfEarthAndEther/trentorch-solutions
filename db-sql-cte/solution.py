with my_cte as (
  select department, avg(salary) as avg_salary from employees group by department
)
select employees.name, employees.department, employees.salary from employees, my_cte where employees.department == my_cte.department and my_cte.avg_salary < employees.salary;
