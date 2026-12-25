# Write your MySQL query statement below
Select max(num) as num
FROM MyNumbers
WHERE num in(
    Select num
    from MyNumbers
    Group by num
    having Count(*)=1
);