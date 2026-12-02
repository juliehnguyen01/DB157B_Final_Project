-- performance_queries.sql
-- Queries used by benchmark.py. Each query starts with a "-- name:" line.
-- To run one by hand:  EXPLAIN (ANALYZE, BUFFERS) <query>;

-- name: Q1_orders_by_customer
SELECT * FROM orders WHERE customer_id = 500;

-- name: Q2_items_by_order
SELECT * FROM order_items WHERE order_id = 50000;

-- name: Q3_orders_date_range
SELECT * FROM orders
WHERE order_date BETWEEN DATE '2026-03-01' AND DATE '2026-03-07';

-- name: Q4_join_customer_orders_items
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.customer_id = 500;

-- name: Q5_customer_orders_in_date_range
SELECT * FROM orders
WHERE customer_id = 500
  AND order_date >= DATE '2026-06-01';

-- name: Q6_product_sales_completed
SELECT SUM(oi.quantity)
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id
WHERE oi.product_id = 2 AND o.status = 'Completed';

-- name: Q7_low_selectivity_status
SELECT * FROM orders WHERE status = 'Completed';
