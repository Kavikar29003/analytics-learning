-- ===========================================================================
-- STAGING SCHEMA — raw landing tables
-- ===========================================================================
-- WHY THIS EXISTS: real companies don't load messy source data straight into
-- constrained production tables — a single duplicate PK or bad foreign key
-- would fail the whole load. Instead, raw data lands here UNCONSTRAINED,
-- gets validated with SQL (which is exactly what you'll practice), and only
-- clean, deduplicated data moves into the Phase 1 tables in 001_core_tables.sql.
--
-- This is a simplified version of what's often called a "bronze" or "raw"
-- layer in a real data warehouse, with 001_core_tables.sql representing the
-- "silver"/cleaned layer.
--
-- These tables intentionally have NO primary keys, NO foreign keys, and NO
-- CHECK constraints — every column just holds whatever the CSV contains,
-- including the duplicates and bad values.
-- ===========================================================================

CREATE SCHEMA IF NOT EXISTS staging;

CREATE TABLE staging.customers_raw (
    customer_id           TEXT,
    signup_date            TEXT,   -- kept as TEXT on purpose — malformed dates shouldn't crash the load
    city                    TEXT,
    state                   TEXT,
    acquisition_channel     TEXT
);

CREATE TABLE staging.sellers_raw (
    seller_id             TEXT,
    seller_name             TEXT,
    category                 TEXT,
    city                       TEXT,
    subscription_tier           TEXT,
    joined_date                   TEXT
);

CREATE TABLE staging.products_raw (
    product_id           TEXT,
    seller_id               TEXT,
    category                  TEXT,
    product_name                TEXT,
    price                         TEXT   -- TEXT so negative/outlier values load without error
);

CREATE TABLE staging.orders_raw (
    order_id             TEXT,
    customer_id             TEXT,
    order_date                TEXT,
    order_status                 TEXT,
    payment_method                  TEXT
);

CREATE TABLE staging.order_items_raw (
    order_item_id       TEXT,
    order_id                TEXT,
    product_id                 TEXT,
    quantity                     TEXT,
    unit_price                     TEXT
);
