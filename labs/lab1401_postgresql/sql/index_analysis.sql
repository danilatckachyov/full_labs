-- План до индекса.
EXPLAIN ANALYZE
SELECT *
FROM order_items
WHERE order_id = 1;

-- Индекс для ускорения поиска позиций заказа.
CREATE INDEX IF NOT EXISTS idx_order_items_order_id
    ON order_items(order_id);

-- План после индекса.
EXPLAIN ANALYZE
SELECT *
FROM order_items
WHERE order_id = 1;

