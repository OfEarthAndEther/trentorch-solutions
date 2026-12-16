select first_name || COALESCE(' ' || last_name, '') as full_name from users;
