SELECT name, case when age<18 then 'minor' when age<65 then 'adult' else 'senior' end as age_group from users;
