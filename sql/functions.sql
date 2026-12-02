
CREATE FUNCTION get_order_total(id INT)
RETURNS DECIMAL
AS $$
    SELECT total_amount
    FROM order_totals
    WHERE order_id = id;
$$ LANGUAGE SQL;


CREATE FUNCTION get_customer_orders(id INT)
RETURNS BIGINT
AS $$
    SELECT COUNT(*)
    FROM orders
    WHERE customer_id = id;
$$ LANGUAGE SQL;


CREATE FUNCTION get_product_sales(id INT)
RETURNS BIGINT
AS $$
    SELECT SUM(quantity)
    FROM order_items
    JOIN orders USING (order_id)
    WHERE product_id = id
    AND status = 'Completed';
$$ LANGUAGE SQL;
