
CREATE VIEW order_details AS
SELECT
    orders.order_id,
    customers.customer_name,
    customers.region,
    orders.order_date,
    orders.status
FROM orders
JOIN customers
    ON orders.customer_id = customers.customer_id;


CREATE VIEW order_totals AS
SELECT
    order_id,
    SUM(quantity * unit_price) AS total_amount
FROM order_items
GROUP BY order_id;


CREATE VIEW category_sales AS
SELECT
    products.category,
    SUM(order_items.quantity) AS total_quantity,
    SUM(order_items.quantity * order_items.unit_price) AS total_sales
FROM order_items
JOIN products
    ON order_items.product_id = products.product_id
JOIN orders
    ON order_items.order_id = orders.order_id
WHERE orders.status = 'Completed'
GROUP BY products.category;
