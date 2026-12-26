select creator_id,
       count(content_type)
from content_items
where creator_id is not null
group by creator_id
having count(content_type) > 3
