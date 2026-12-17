select name, department, salary from employees e where salary > ( select avg(salary) from employees where employees.department == e.department);
