-- -- Method 1: Coalesce 
-- select first_name || COALESCE(' ' || last_name, '') as full_name from users;

-- Method 2: Case version 
SELECT CASE WHEN last_name IS NULL THEN first_name
ELSE first_name || ' ' || last_name END AS full_name
FROM users;
