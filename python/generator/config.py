"""
Meridian Commerce — Synthetic Dataset Generator
Module 1: Configuration

This module holds every setting the generator needs, in one place,
so later modules (customers, sellers, products, orders, etc.) just
import from here instead of hardcoding numbers.

Nothing in this file generates data yet — that starts in Module 2.
Run this file directly to sanity-check your config before we build further.
"""

import os
import random
import numpy as np

# ---------------------------------------------------------------------------
# REPRODUCIBILITY
# ---------------------------------------------------------------------------
# Same seed = same "random" data every time you regenerate.
# Change SEED if you ever want a fresh random dataset instead of a repeatable one.
SEED = 42
random.seed(SEED)
np.random.seed(SEED)

# ---------------------------------------------------------------------------
# OUTPUT PATHS
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTPUT_DIR = os.path.join(BASE_DIR, "datasets")

# Each entity gets its own CSV inside /datasets
OUTPUT_FILES = {
    "customers": os.path.join(OUTPUT_DIR, "customers.csv"),
    "sellers": os.path.join(OUTPUT_DIR, "sellers.csv"),
    "products": os.path.join(OUTPUT_DIR, "products.csv"),
    "orders": os.path.join(OUTPUT_DIR, "orders.csv"),
    "order_items": os.path.join(OUTPUT_DIR, "order_items.csv"),
    "deliveries": os.path.join(OUTPUT_DIR, "deliveries.csv"),
    "marketing_campaigns": os.path.join(OUTPUT_DIR, "marketing_campaigns.csv"),
}

# ---------------------------------------------------------------------------
# DATASET VOLUMES
# ---------------------------------------------------------------------------
N_CUSTOMERS = 10_000
N_SELLERS = 600
N_PRODUCTS = 2_000
N_ORDERS = 60_000
N_ORDER_ITEMS = 120_000
N_DELIVERIES = 60_000          # one per order, matches N_ORDERS
N_MARKETING_CAMPAIGNS = 50

# ---------------------------------------------------------------------------
# FAKER LOCALE
# ---------------------------------------------------------------------------
# en_IN gives us Indian-style names/addresses to match Meridian's primary market.
# We'll add a small en_GB slice later for the UK pilot when we build the orders module.
FAKER_LOCALE_INDIA = "en_IN"
FAKER_LOCALE_UK = "en_GB"

# ---------------------------------------------------------------------------
# BUSINESS DOMAIN VALUES
# (kept here, not hardcoded in generator modules, so they're easy to tweak later)
# ---------------------------------------------------------------------------
PRODUCT_CATEGORIES = [
    "Fashion", "Electronics", "Home & Kitchen", "Grocery",
    "Beauty & Personal Care", "Sports & Fitness", "Books", "Toys",
]

SELLER_SUBSCRIPTION_TIERS = ["Basic", "Pro", "Premium"]

INDIAN_CITIES = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai",
    "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Patna",
    "Lucknow", "Surat", "Indore", "Bhopal", "Nagpur",
]

UK_PILOT_CITIES = ["London", "Manchester", "Birmingham"]  # small pilot, used sparingly

ACQUISITION_CHANNELS = [
    "Organic Search", "Paid Search", "Social Media", "Referral",
    "Email", "Direct", "Affiliate",
]

ORDER_STATUSES = ["Delivered", "Shipped", "Cancelled", "Refunded", "Processing"]
PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery"]
DELIVERY_STATUSES = ["On Time", "Late", "Failed", "Pending"]
MARKETING_CHANNELS = ["Google Ads", "Meta Ads", "Instagram", "Email", "Influencer", "SMS"]

# ---------------------------------------------------------------------------
# DATA QUALITY PROBLEM INJECTION RATES
# ---------------------------------------------------------------------------
# These control HOW MUCH mess gets injected into each dataset.
# Each value is a probability (0.0 to 1.0) applied per-row during generation.
# This is intentional — real production data is never clean, and Day 1 taught
# you to validate before trusting. These rates are what your validation
# queries will be catching later.
DATA_QUALITY = {
    "null_rate": 0.02,                 # e.g. missing category, missing price
    "duplicate_row_rate": 0.005,       # duplicate order_id appearing twice
    "negative_price_rate": 0.003,      # data entry errors
    "zero_quantity_rate": 0.002,       # invalid order_items rows
    "future_date_rate": 0.002,         # bad timestamp entries
    "backdated_delivery_rate": 0.01,   # delivered_date before promised_date somehow logged wrong
    "extra_whitespace_rate": 0.03,     # "  Electronics" instead of "Electronics"
    "inconsistent_casing_rate": 0.03,  # "electronics" vs "Electronics" vs "ELECTRONICS"
    "cancelled_order_rate": 0.06,      # realistic cancellation rate
    "refunded_order_rate": 0.03,       # realistic refund rate
    "late_delivery_rate": 0.12,        # realistic SLA miss rate
    "outlier_price_rate": 0.002,       # a few absurdly high prices
}

# ---------------------------------------------------------------------------
# DATE RANGE FOR THE SYNTHETIC HISTORY
# ---------------------------------------------------------------------------
# Roughly 18 months of history, ending "today" in the fictional world.
# Q2 (Apr-Jun) is where we've told Priya (Marketing) there were pipeline issues —
# later modules will concentrate some of the messiness there on purpose.
HISTORY_START_YEAR = 2024
HISTORY_START_MONTH = 1
HISTORY_END_YEAR = 2025
HISTORY_END_MONTH = 6


def print_config_summary():
    """Quick sanity check — run this file directly to confirm config loads correctly."""
    print("=" * 60)
    print("MERIDIAN COMMERCE — DATASET GENERATOR CONFIG")
    print("=" * 60)
    print(f"Seed: {SEED}")
    print(f"Output directory: {OUTPUT_DIR}")
    print("-" * 60)
    print("Planned volumes:")
    print(f"  Customers:            {N_CUSTOMERS:,}")
    print(f"  Sellers:              {N_SELLERS:,}")
    print(f"  Products:             {N_PRODUCTS:,}")
    print(f"  Orders:                {N_ORDERS:,}")
    print(f"  Order Items:          {N_ORDER_ITEMS:,}")
    print(f"  Deliveries:            {N_DELIVERIES:,}")
    print(f"  Marketing Campaigns:  {N_MARKETING_CAMPAIGNS:,}")
    print("-" * 60)
    print(f"Product categories ({len(PRODUCT_CATEGORIES)}): {PRODUCT_CATEGORIES}")
    print(f"Cities: {len(INDIAN_CITIES)} Indian + {len(UK_PILOT_CITIES)} UK pilot")
    print("-" * 60)
    print("Data quality injection rates:")
    for key, val in DATA_QUALITY.items():
        print(f"  {key:28s}: {val:.1%}")
    print("=" * 60)
    print("Config OK. Ready for Module 2 (Customer Generator) when you are.")


if __name__ == "__main__":
    print_config_summary()
