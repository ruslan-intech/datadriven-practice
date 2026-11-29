SELECT user_id, event_name AS first_event
FROM (
    SELECT user_id, event_name,
           ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_ts, event_uuid) AS rn
    FROM app_event_deliveries
    WHERE user_id IS NOT NULL
) t
WHERE rn = 1;
