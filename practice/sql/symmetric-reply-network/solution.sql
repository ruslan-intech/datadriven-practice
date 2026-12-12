WITH replies AS (
    SELECT sender_id AS a, reply_to AS b
    FROM chat_msgs
    WHERE reply_to IS NOT NULL
)
SELECT a AS user_a, b AS user_b 
FROM replies
UNION
SELECT b, a FROM replies
ORDER BY user_a, user_b;
