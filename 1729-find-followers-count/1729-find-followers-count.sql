# Write your MySQL query statement below
SELECT user_id,Count(follower_id) as followers_count
FROM Followers
Group by user_id
Order by user_id;