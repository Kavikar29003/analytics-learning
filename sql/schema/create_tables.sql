-- ===========================================================================
-- MERIDIAN COMMERCE — DATABASE SCHEMA (v1)
-- ===========================================================================
-- Run this AFTER creating the database itself, e.g.:
--   createdb meridian_commerce
--   psql -d meridian_commerce -f create_tables.sql
--
-- Order matters: tables with foreign keys must be created after the tables
-- they reference. This script is ordered correctly top to bottom.
-- ===========================================================================

-- ---------------------------------------------------------------------------
-- CUSTOMERS
-- ---------------------------------------------------------------------------
CREATE TABLE customers (
    customer_id         VARCHAR(20) PRIMARY KEY,
    signup_date          DATE NOT NULL,
    city                  VARCHAR(100),
    state                 VARCHAR(100),
    acquisition_channel   VARCHAR(50)
);

-- ---------------------------------------------------------------------------
-- SELLERS
-- ---------------------------------------------------------------------------
CREATE TABLE sellers (
    seller_id           VARCHAR(20) PRIMARY KEY,
    seller_name          VARCHAR(200) NOT NULL,
    category              VARCHAR(100),
    city                  VARCHAR(100),
    subscription_tier     VARCHAR(20) CHECK (subscription_tier IN ('Basic', 'Pro', 'Premium')),
    joined_date           DATE NOT NULL
);

-- ---------------------------------------------------------------------------
-- PRODUCTS
-- ---------------------------------------------------------------------------
CREATE TABLE products (
    product_id           VARCHAR(20) PRIMARY KEY,
    seller_id             VARCHAR(20) NOT NULL REFERENCES sellers(seller_id),
    category               VARCHAR(100),
    product_name           VARCHAR(300),
    price                   NUMERIC(10, 2)
    -- NOTE: intentionally NOT adding a CHECK (price > 0) constraint here.
    -- We WANT some negative/invalid prices to slip through in the synthetic
    -- data, on purpose, so you have real dirty data to catch with SQL later.
);

-- ---------------------------------------------------------------------------
-- ORDERS
-- ---------------------------------------------------------------------------
CREATE TABLE orders (
    order_id             VARCHAR(20) PRIMARY KEY,
    customer_id           VARCHAR(20) REFERENCES customers(customer_id),
    order_date             TIMESTAMP,
    order_status            VARCHAR(20),
    payment_method          VARCHAR(30)
);

-- ---------------------------------------------------------------------------
-- ORDER ITEMS
-- ---------------------------------------------------------------------------
CREATE TABLE order_items (
    order_item_id        VARCHAR(20) PRIMARY KEY,
    order_id               VARCHAR(20) REFERENCES orders(order_id),
    product_id              VARCHAR(20) REFERENCES products(product_id),
    quantity                 INTEGER,
    unit_price                NUMERIC(10, 2)
);

-- ---------------------------------------------------------------------------
-- DELIVERIES
-- ---------------------------------------------------------------------------
CREATE TABLE deliveries (
    order_id             VARCHAR(20) PRIMARY KEY REFERENCES orders(order_id),
    promised_date          DATE,
    delivered_date          DATE,
    warehouse_id             VARCHAR(20),
    delivery_status           VARCHAR(20)
);

-- ---------------------------------------------------------------------------
-- MARKETING CAMPAIGNS
-- ---------------------------------------------------------------------------
CREATE TABLE marketing_campaigns (
    campaign_id          VARCHAR(20) PRIMARY KEY,
    channel                VARCHAR(50),
    start_date              DATE,
    end_date                DATE,
    spend                     NUMERIC(12, 2),
    target_segment             VARCHAR(100)
);

-- ---------------------------------------------------------------------------
-- INDEXES (added now for the columns we'll filter/join on most —
-- we'll discuss WHY each of these matters when we hit the indexing lesson)
-- ---------------------------------------------------------------------------
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
CREATE INDEX idx_orders_order_date ON orders(order_date);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_order_items_product_id ON order_items(product_id);
CREATE INDEX idx_products_seller_id ON products(seller_id);

-- ===========================================================================
-- END OF SCHEMA v1
-- We will ALTER this schema later as new topics require it
-- (e.g. adding a returns table when we cover more complex joins).
-- ===========================================================================
