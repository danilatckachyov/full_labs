-- 1. Все заказы пользователей с итоговой суммой.
SELECT
    o.order_id,
    u.full_name,
    o.order_date,
    o.status,
    SUM(oi.quantity * oi.unit_price) AS total_amount
FROM orders AS o
JOIN users AS u ON o.user_id = u.user_id
JOIN order_items AS oi ON o.order_id = oi.order_id
GROUP BY o.order_id, u.full_name, o.order_date, o.status
ORDER BY total_amount DESC;

-- 2. Отчет по категориям с фильтром по выручке.
SELECT
    p.category,
    SUM(oi.quantity) AS total_sold,
    SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM order_items AS oi
JOIN products AS p ON oi.product_id = p.product_id
GROUP BY p.category
HAVING SUM(oi.quantity * oi.unit_price) > 10000
ORDER BY total_revenue DESC;

-- 3. Топ-3 пользователей по сумме заказов.
WITH user_totals AS (
    SELECT
        u.user_id,
        u.full_name,
        SUM(oi.quantity * oi.unit_price) AS total_spent
    FROM users AS u
    JOIN orders AS o ON u.user_id = o.user_id
    JOIN order_items AS oi ON o.order_id = oi.order_id
    GROUP BY u.user_id, u.full_name
)
SELECT user_id, full_name, total_spent
FROM user_totals
ORDER BY total_spent DESC
LIMIT 3;

