select employees.name as employee, manager.name as manager from employees JOIN employees as manager ON employees.manager_id == manager.id;
