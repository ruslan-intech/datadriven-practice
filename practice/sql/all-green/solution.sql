with cte as (
  select 
    repo_name,
    count(*) as success_count
  from ci_builds
  where status = 'success'
  group by repo_name
)
select *
from cte
order by success_count desc
