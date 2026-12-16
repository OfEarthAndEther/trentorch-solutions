select name, department, salary from employees e where salary > (select avg(salary) from employees where department = e.department);
