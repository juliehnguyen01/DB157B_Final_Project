SELECT * FROM customers
LIMIT 10;


SELECT * FROM products
LIMIT 10;


SELECT * FROM products
WHERE category = 'Electronics'
LIMIT 10;


SELECT * FROM orders
WHERE customer_id = 1
LIMIT 10;


SELECT * FROM order_details
LIMIT 10;


SELECT * FROM order_totals
LIMIT 10;


SELECT * FROM category_sales;


SELECT get_order_total(1);


SELECT get_customer_orders(1);


SELECT get_product_sales(2);
