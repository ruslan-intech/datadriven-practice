SELECT 
 user_id,	
 username,
 email,	
 signup_date,	
 account_status,	
 age_bucket
FROM users
WHERE DATE_FORMAT(signup_date, '%Y-%m') = '2025-02'
