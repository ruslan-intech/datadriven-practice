with cte as (
  SELECT DISTINCT
    sender_id,
    channel
  FROM chat_msgs
  WHERE channel in ('#engineering', '#data-team')
)
SELECT 
  sender_id
FROM cte
GROUP BY sender_id
HAVING COUNT() = 2
