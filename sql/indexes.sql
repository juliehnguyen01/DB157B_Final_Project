-- indexes.sql
-- B-tree (B+-tree) indexes for the indexing experiment.
-- PostgreSQL does NOT auto-index foreign key columns, so the FK columns
-- below start out unindexed (only PRIMARY KEY / UNIQUE columns have indexes).

CREATE INDEX IF NOT EXISTS idx_orders_customer_id
    ON orders(customer_id);

CREATE INDEX IF NOT EXISTS idx_orders_order_date
    ON orders(order_date);

CREATE INDEX IF NOT EXISTS idx_orders_status
    ON orders(status);                       -- low selectivity (4 values)

CREATE INDEX IF NOT EXISTS idx_orders_customer_date
    ON orders(customer_id, order_date);      -- composite index

CREATE INDEX IF NOT EXISTS idx_order_items_order_id
    ON order_items(order_id);

CREATE INDEX IF NOT EXISTS idx_order_items_product_id
    ON order_items(product_id);

ANALYZE;
