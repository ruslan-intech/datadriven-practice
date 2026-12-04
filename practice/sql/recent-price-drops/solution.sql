with cte as (
  select 
    p.product_id, 
    p.product_name,
    transaction_date,
    max(transaction_date) over() as max_transaction_date,
    in_stock
  from transactions t
  join products p
  on p.product_id = t.product_id
)
select
  product_id, 
  product_name  
from products
where in_stock = True
union
select
  product_id, 
  product_name  
from cte
where date_diff('day', transaction_date, max_transaction_date) < 6
