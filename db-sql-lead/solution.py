SELECT
user_id,
event,
LEAD(event) over(partition by user_id) as next_event
from events;
