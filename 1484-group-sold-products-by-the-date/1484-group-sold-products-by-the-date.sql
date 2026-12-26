# Write your MySQL query statement below
SELECT  sell_date,
count(DISTINCT product) as num_sold,
group_concat(DISTINCT product separator ',') as products
FROM Activities
GROUP by sell_date
order by sell_date;