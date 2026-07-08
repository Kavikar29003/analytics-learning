-- ===========================================================================
-- PROJECT 01 — Q2 Data Validation for Priya (Marketing)
-- ===========================================================================
-- Stakeholder: Priya Nair, Marketing Manager
-- Ask: "Which categories drove Q2 revenue, and can I trust this data given
--       the April pipeline issues?"
--
-- This file documents the validation pass performed BEFORE any revenue
-- number was handed back to Marketing — including two real bugs caught
-- and fixed along the way (see notes inline).
-- ===========================================================================

-- ---------------------------------------------------------------------------
-- 1. VOLUME SHAPE CHECK — does monthly order volume match the known growth
--    narrative? (steady 2024, Q4 2024 referral spike, calmer 2025)
-- ---------------------------------------------------------------------------
-- NOTE: first attempt at this query returned suspiciously small, patterned
-- numbers (31, 29, 31, 30...) that turned out to exactly match days-per-month
-- — a CSV import column misalignment, not a SQL bug. Re-imported the CSV
-- correctly before re-running this.
SELECT
    DATE_TRUNC('month', order_date::DATE) AS month,
    COUNT(DISTINCT order_id) AS no_of_orders
FROM staging.orders_raw
GROUP BY DATE_TRUNC('month', order_date::DATE)
ORDER BY DATE_TRUNC('month', order_date::DATE) ASC;

-- Result: confirmed growth ratios approx match design assumptions
-- (baseline ~1,570/mo -> ~2,530/mo mid-2024 [1.6x] -> ~7,070/mo Q4 spike [4.5x]
--  -> ~3,140/mo settled 2025 [2.0x]). Also surfaced ~61 orders dated in 2026 —
-- the "pipeline issue" anomaly Priya flagged (see #3 below).

-- ---------------------------------------------------------------------------
-- 2. DUPLICATE CHECK
-- ---------------------------------------------------------------------------
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS distinct_order_ids,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_rows
FROM staging.orders_raw;
-- Result: 60,300 total rows vs 60,000 distinct order_ids -> 300 duplicates.

-- ---------------------------------------------------------------------------
-- 3. IMPOSSIBLE / FUTURE DATES
-- ---------------------------------------------------------------------------
SELECT COUNT(*) AS impossible_date_orders
FROM staging.orders_raw
WHERE order_date::DATE >= '2026-01-01';
-- Result: ~61 orders with dates in 2026 -- confirms the pipeline anomaly.

-- ---------------------------------------------------------------------------
-- 4. STATUS BREAKDOWN (>5% of total volume only)
-- ---------------------------------------------------------------------------
-- NOTE: first version used integer division (100 * count / total), which
-- truncates before ROUND ever runs -- produced four suspiciously round
-- percentages (6.0, 76.0, 5.0, 8.0) that didn't match hand-calculated values.
-- Fixed by forcing numeric division: 100.0 instead of 100.
WITH totals AS (
    SELECT COUNT(DISTINCT order_id) AS total_orders
    FROM staging.orders_raw
)
SELECT
    order_status,
    COUNT(DISTINCT order_id) AS status_count,
    ROUND(100.0 * COUNT(DISTINCT order_id) / totals.total_orders, 1) AS pct_total
FROM staging.orders_raw, totals
GROUP BY order_status, totals.total_orders
HAVING COUNT(DISTINCT order_id) > 0.05 * totals.total_orders;
-- Result: Delivered 76.5%, Shipped 8.6%, Cancelled 6.4%, Processing 5.2%.
-- Refunded (~3.3%) filtered out by the 5% HAVING threshold.
