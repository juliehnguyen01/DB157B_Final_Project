
INSERT INTO customers (customer_name, email, region)
SELECT
    'Customer ' || i,
    'customer' || i || '@example.com',
    CASE
        WHEN i % 4 = 0 THEN 'West'
        WHEN i % 4 = 1 THEN 'East'
        WHEN i % 4 = 2 THEN 'North'
        ELSE 'South'
    END
FROM generate_series(1, 1000) AS i;


INSERT INTO products (product_name, category, price)
SELECT
    'Product ' || i,
    CASE
        WHEN i % 5 = 0 THEN 'Food'
        WHEN i % 5 = 1 THEN 'Clothes'
        WHEN i % 5 = 2 THEN 'Books'
        WHEN i % 5 = 3 THEN 'Toys'
        ELSE 'Electronics'
    END,
    10 + i
FROM generate_series(1, 500) AS i;


INSERT INTO orders (customer_id, order_date, status)
SELECT
    (i % 1000) + 1,
    DATE '2026-01-01' + (i % 365),
    CASE
        WHEN i % 4 = 0 THEN 'Pending'
        WHEN i % 4 = 1 THEN 'Completed'
        WHEN i % 4 = 2 THEN 'Shipped'
        ELSE 'Cancelled'
    END
FROM generate_series(1, 100000) AS i;


INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT
    orders.order_id,
    products.product_id,
    1,
    products.price
FROM orders
JOIN products
    ON products.product_id = (orders.order_id % 500) + 1;


INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT
    orders.order_id,
    products.product_id,
    2,
    products.price
FROM orders
JOIN products
    ON products.product_id = ((orders.order_id + 1) % 500) + 1;
