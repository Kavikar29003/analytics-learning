-- ===========================================================================
-- MIGRATION 001 — CORE BUSINESS TABLES
-- Meridian Commerce
-- ===========================================================================
-- Phase 1 of the warehouse. This is the minimum a company needs before it
-- can even take an order: who's buying, who's selling, what's for sale,
-- and the transaction itself.
--
-- Everything else (deliveries, marketing, returns, payments, support,
-- website events, A/B tests, inventory, warehouses) arrives in later
-- migrations, matching the module where we actually need it.
--
-- Run:
--   createdb meridian_commerce
--   psql -d meridian_commerce -f 001_core_tables.sql
-- ===========================================================================

-- ---------------------------------------------------------------------------
-- CUSTOMERS
-- Owned by: Growth / CRM team
-- Answers: Who are our customers? Where do they come from? How fast are we
--          acquiring them? What's our base for retention/cohort analysis?
-- Common data-quality issues: missing city/state, duplicate signups from
--          re-registration, inconsistent acquisition_channel casing.
-- Connects to: orders (one customer → many orders)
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
-- Owned by: Marketplace / Seller Operations team
-- Answers: Who sells on our platform? Which subscription tier are they on?
--          Which sellers are worth retaining vs. churning risk?
-- Common data-quality issues: inconsistent category labeling, sellers with
--          no products (onboarded but never listed), stale subscription tiers.
-- Connects to: products (one seller → many products)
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
-- Owned by: Catalog / Merchandising team
-- Answers: What's actually for sale? What's the category mix? Is pricing
--          consistent within a category? Which sellers list the most SKUs?
-- Common data-quality issues: negative/zero prices (data entry error),
--          missing category, duplicate product listings, extra whitespace
--          or inconsistent casing in category names.
-- Connects to: sellers (many products → one seller), order_items (one
--          product → many line items across many orders)
-- ---------------------------------------------------------------------------
CREATE TABLE products (
    product_id           VARCHAR(20) PRIMARY KEY,
    seller_id             VARCHAR(20) NOT NULL REFERENCES sellers(seller_id),
    category               VARCHAR(100),
    product_name           VARCHAR(300),
    price                   NUMERIC(10, 2)
    -- Deliberately NO CHECK (price > 0) constraint — see note in README on
    -- why we let some bad data through instead of blocking it at the DB level.
);

-- ---------------------------------------------------------------------------
-- ORDERS
-- Owned by: Commerce / Sales Operations
-- Answers: How much are we selling? What's order volume by day/month? What's
--          our cancellation/refund rate? What payment methods dominate?
-- Common data-quality issues: duplicate order_id, future-dated orders,
--          inconsistent status values, orders with no matching customer.
-- Connects to: customers (many orders → one customer), order_items (one
--          order → many line items)
-- ---------------------------------------------------------------------------
CREATE TABLE orders (
    order_id             VARCHAR(20) PRIMARY KEY,
    customer_id           VARCHAR(20) REFERENCES customers(customer_id),
    order_date             TIMESTAMP,
    order_status            VARCHAR(20),
    payment_method          VARCHAR(30)
);

-- ---------------------------------------------------------------------------
-- ORDER_ITEMS
-- Owned by: Commerce Ops / Finance (this is the line-item source of truth
--          for revenue — orders alone can't tell you WHAT was sold)
-- Answers: What's actual SKU-level revenue? What's Average Order Value?
--          What products/categories drive revenue vs. volume?
-- Common data-quality issues: zero/negative quantity, unit_price that
--          doesn't match the product's catalog price (price changed after
--          order, or data entry error — you'll need to reason about which).
-- Connects to: orders (many items → one order), products (many items →
--          one product)
-- ---------------------------------------------------------------------------
CREATE TABLE order_items (
    order_item_id        VARCHAR(20) PRIMARY KEY,
    order_id               VARCHAR(20) REFERENCES orders(order_id),
    product_id              VARCHAR(20) REFERENCES products(product_id),
    quantity                 INTEGER,
    unit_price                NUMERIC(10, 2)
);

-- ---------------------------------------------------------------------------
-- INDEXES
-- Added now because these are the columns Phase 1 analysis will filter/join
-- on constantly. We'll cover WHY indexes matter (and their tradeoffs) as a
-- dedicated lesson once you're comfortable with joins.
-- ---------------------------------------------------------------------------
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
CREATE INDEX idx_orders_order_date ON orders(order_date);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_order_items_product_id ON order_items(product_id);
CREATE INDEX idx_products_seller_id ON products(seller_id);

-- ===========================================================================
-- END OF MIGRATION 001
-- Next migration (002) will be created in the module where we first NEED
-- deliveries — likely the Operations stakeholder module.
-- ===========================================================================
