SELECT
name,
CAST(strftime('%Y', '2024-06-30') as integer) - CAST(strftime('%Y', birth_date) as integer) - (strftime('%m-%d', '2024-06-30') < strftime('%m-%d', birth_date)) as age_years,
CAST(julianday('2024-06-30')-julianday(registered_on) as integer) as days_registered
from users;
