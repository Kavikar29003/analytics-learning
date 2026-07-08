"""
Meridian Commerce — Synthetic Dataset Generator
Module 2: Phase 1 Generator (customers, sellers, products, orders, order_items)

Design decisions are explained inline as comments, at the point where each
decision actually matters — not as separate documentation, so you see WHY
next to the code that implements it.

Run: python3 generate_phase1.py
Output: CSVs land in ../../datasets/
"""

import random
import numpy as np
import pandas as pd
from datetime import date, timedelta
from faker import Faker

import config as cfg

fake_in = Faker(cfg.FAKER_LOCALE_INDIA)
fake_uk = Faker(cfg.FAKER_LOCALE_UK)
Faker.seed(cfg.SEED)

# ===========================================================================
# HELPER: weighted month sampling
# ===========================================================================
# WHY a helper instead of inlining this per-table: both customers (Growth's
# referral spike) and orders (which should show real seasonality later) need
# "pick a date, but not uniformly" logic. Writing it once now means Module 4
# (orders) reuses it instead of re-solving the same problem.

def month_range(start_year, start_month, end_year, end_month):
    months = []
    y, m = start_year, start_month
    while (y, m) <= (end_year, end_month):
        months.append((y, m))
        m += 1
        if m > 12:
            m = 1
            y += 1
    return months

ALL_MONTHS = month_range(cfg.HISTORY_START_YEAR, cfg.HISTORY_START_MONTH,
                          cfg.HISTORY_END_YEAR, cfg.HISTORY_END_MONTH)

def days_in_month(year, month):
    if month == 12:
        nxt = date(year + 1, 1, 1)
    else:
        nxt = date(year, month + 1, 1)
    return (nxt - date(year, month, 1)).days

def random_date_in_month(year, month):
    d = random.randint(1, days_in_month(year, month))
    return date(year, month, d)

# ===========================================================================
# CUSTOMERS
# ===========================================================================
# DESIGN DECISION 1 — Monthly weights.
# Ananya's narrative: steady growth through 2024, a referral spike in Q4 2024
# (Oct/Nov/Dec), then modest steady growth into 2025. We encode that as a
# weight per month, then use random.choices(..., weights=...) to sample
# months proportionally to those weights — NOT a fixed row-count per month,
# so this scales correctly if N_CUSTOMERS in config.py ever changes.
def build_month_weights():
    weights = {}
    for (y, m) in ALL_MONTHS:
        if (y, m) < (2024, 4):
            weights[(y, m)] = 1.0          # early 2024: modest baseline
        elif (y, m) < (2024, 10):
            weights[(y, m)] = 1.6          # mid-2024: steady climb
        elif (y, m) in [(2024, 10), (2024, 11), (2024, 12)]:
            weights[(y, m)] = 4.5          # Q4 2024: referral spike
        else:
            weights[(y, m)] = 2.0          # 2025: settles to modest-but-higher-than-start
    return weights

MONTH_WEIGHTS = build_month_weights()

# DESIGN DECISION 2 — Channel mix shifts during the spike.
# Normal months: Organic Search and Paid Search dominate. During the Q4 2024
# spike specifically, Referral's share jumps hard (that's WHY it's a spike),
# and other channels shrink proportionally — a real referral viral moment
# doesn't just add referral signups on top, it also somewhat cannibalizes
# organic attention share, which is a realistic (and debatable — good for a
# future interview discussion) modeling choice.
NORMAL_CHANNEL_WEIGHTS = {
    "Organic Search": 0.28, "Paid Search": 0.22, "Social Media": 0.15,
    "Referral": 0.10, "Email": 0.10, "Direct": 0.10, "Affiliate": 0.05,
}
SPIKE_CHANNEL_WEIGHTS = {
    "Organic Search": 0.15, "Paid Search": 0.12, "Social Media": 0.13,
    "Referral": 0.45, "Email": 0.06, "Direct": 0.06, "Affiliate": 0.03,
}

# DESIGN DECISION 3 — UK pilot timing.
# UK cities only start appearing from 2025 onward (soft-launch, per Ananya),
# and even then at low volume — capped at ~4% of that period's signups.
UK_START = (2025, 1)
UK_SHARE_OF_PERIOD = 0.04

def generate_customers(n=cfg.N_CUSTOMERS):
    rows = []
    months_list = list(MONTH_WEIGHTS.keys())
    weights_list = list(MONTH_WEIGHTS.values())

    for i in range(n):
        customer_id = f"CUST{i+1:06d}"
        year, month = random.choices(months_list, weights=weights_list, k=1)[0]
        signup_date = random_date_in_month(year, month)

        is_spike_month = (year, month) in [(2024, 10), (2024, 11), (2024, 12)]
        channel_weights = SPIKE_CHANNEL_WEIGHTS if is_spike_month else NORMAL_CHANNEL_WEIGHTS
        acquisition_channel = random.choices(
            list(channel_weights.keys()), weights=list(channel_weights.values()), k=1
        )[0]

        # UK vs India assignment
        is_uk_eligible = (year, month) >= UK_START
        use_uk = is_uk_eligible and (random.random() < UK_SHARE_OF_PERIOD)
        if use_uk:
            city = random.choice(cfg.UK_PILOT_CITIES)
            state = "UK"
        else:
            city = random.choice(cfg.INDIAN_CITIES)
            state = fake_in.state()

        # --- intentional data quality issues (per config.DATA_QUALITY) ---
        if random.random() < cfg.DATA_QUALITY["null_rate"]:
            city = None
        if random.random() < cfg.DATA_QUALITY["extra_whitespace_rate"]:
            acquisition_channel = f"  {acquisition_channel}  "
        if random.random() < cfg.DATA_QUALITY["inconsistent_casing_rate"]:
            acquisition_channel = acquisition_channel.strip().upper()

        rows.append({
            "customer_id": customer_id,
            "signup_date": signup_date,
            "city": city,
            "state": state,
            "acquisition_channel": acquisition_channel,
        })

    df = pd.DataFrame(rows)

    # duplicate injection — a small number of customer_ids appear twice,
    # simulating a real double-registration / pipeline bug
    n_dupes = int(len(df) * cfg.DATA_QUALITY["duplicate_row_rate"])
    if n_dupes > 0:
        dupes = df.sample(n=n_dupes, random_state=cfg.SEED)
        df = pd.concat([df, dupes], ignore_index=True)

    return df


# ===========================================================================
# SELLERS
# ===========================================================================
def generate_sellers(n=cfg.N_SELLERS):
    rows = []
    for i in range(n):
        seller_id = f"SELL{i+1:05d}"
        category = random.choice(cfg.PRODUCT_CATEGORIES)
        if random.random() < cfg.DATA_QUALITY["inconsistent_casing_rate"]:
            category = category.lower()
        rows.append({
            "seller_id": seller_id,
            "seller_name": fake_in.company(),
            "category": category,
            "city": random.choice(cfg.INDIAN_CITIES),
            "subscription_tier": random.choices(
                cfg.SELLER_SUBSCRIPTION_TIERS, weights=[0.5, 0.35, 0.15], k=1
            )[0],
            "joined_date": random_date_in_month(*random.choice(ALL_MONTHS)),
        })
    return pd.DataFrame(rows)


# ===========================================================================
# PRODUCTS
# ===========================================================================
def generate_products(sellers_df, n=cfg.N_PRODUCTS):
    rows = []
    seller_ids = sellers_df["seller_id"].tolist()
    # base price ranges per category — keeps prices realistic rather than
    # uniform random, so later "average price by category" queries produce
    # sensible, teachable output instead of noise
    price_ranges = {
        "Fashion": (299, 3999), "Electronics": (999, 59999),
        "Home & Kitchen": (199, 12999), "Grocery": (20, 999),
        "Beauty & Personal Care": (99, 2999), "Sports & Fitness": (299, 9999),
        "Books": (99, 1499), "Toys": (149, 4999),
    }
    for i in range(n):
        product_id = f"PROD{i+1:06d}"
        seller_id = random.choice(seller_ids)
        category = random.choice(cfg.PRODUCT_CATEGORIES)
        lo, hi = price_ranges[category]
        price = round(random.uniform(lo, hi), 2)

        if random.random() < cfg.DATA_QUALITY["negative_price_rate"]:
            price = -abs(price)
        if random.random() < cfg.DATA_QUALITY["outlier_price_rate"]:
            price = price * random.uniform(15, 40)  # absurd outlier
        if random.random() < cfg.DATA_QUALITY["null_rate"]:
            category = None

        rows.append({
            "product_id": product_id,
            "seller_id": seller_id,
            "category": category,
            "product_name": fake_in.word().title() + " " + (category or "Item"),
            "price": price,
        })
    return pd.DataFrame(rows)


# ===========================================================================
# ORDERS
# ===========================================================================
def generate_orders(customers_df, n=cfg.N_ORDERS):
    rows = []
    customer_ids = customers_df["customer_id"].tolist()
    months_list = list(MONTH_WEIGHTS.keys())
    weights_list = list(MONTH_WEIGHTS.values())

    for i in range(n):
        order_id = f"ORD{i+1:07d}"
        customer_id = random.choice(customer_ids)
        year, month = random.choices(months_list, weights=weights_list, k=1)[0]
        order_date = random_date_in_month(year, month)

        status = random.choices(
            ["Delivered", "Shipped", "Processing", "Cancelled", "Refunded"],
            weights=[0.72, 0.08, 0.05,
                     cfg.DATA_QUALITY["cancelled_order_rate"],
                     cfg.DATA_QUALITY["refunded_order_rate"]],
            k=1
        )[0]
        payment_method = random.choice(cfg.PAYMENT_METHODS)

        # Q2 2025 (Apr-Jun) — the "pipeline issues" window Priya flagged —
        # gets extra future-dated / malformed timestamps concentrated there,
        # not spread evenly, so your validation queries have a real pattern
        # to discover rather than random uniform noise.
        if (year, month) in [(2025, 4), (2025, 5), (2025, 6)]:
            if random.random() < cfg.DATA_QUALITY["future_date_rate"] * 3:
                order_date = date(2026, random.randint(1, 6), random.randint(1, 28))

        rows.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "order_date": order_date,
            "order_status": status,
            "payment_method": payment_method,
        })

    df = pd.DataFrame(rows)
    n_dupes = int(len(df) * cfg.DATA_QUALITY["duplicate_row_rate"])
    if n_dupes > 0:
        dupes = df.sample(n=n_dupes, random_state=cfg.SEED)
        df = pd.concat([df, dupes], ignore_index=True)
    return df


# ===========================================================================
# ORDER_ITEMS
# ===========================================================================
def generate_order_items(orders_df, products_df, n=cfg.N_ORDER_ITEMS):
    rows = []
    order_ids = orders_df["order_id"].tolist()
    products_lookup = products_df.set_index("product_id")["price"].to_dict()
    product_ids = products_df["product_id"].tolist()

    for i in range(n):
        order_item_id = f"OI{i+1:07d}"
        product_id = random.choice(product_ids)
        catalog_price = products_lookup.get(product_id, 0)
        # unit_price normally mirrors catalog price at time of purchase;
        # small random variation simulates promotions/discounts
        unit_price = round(catalog_price * random.uniform(0.85, 1.0), 2) if catalog_price and catalog_price > 0 else catalog_price
        quantity = random.choices([1, 2, 3, 4], weights=[0.65, 0.2, 0.1, 0.05], k=1)[0]

        if random.random() < cfg.DATA_QUALITY["zero_quantity_rate"]:
            quantity = 0

        rows.append({
            "order_item_id": order_item_id,
            "order_id": random.choice(order_ids),
            "product_id": product_id,
            "quantity": quantity,
            "unit_price": unit_price,
        })
    return pd.DataFrame(rows)


# ===========================================================================
# MAIN
# ===========================================================================
if __name__ == "__main__":
    print("Generating customers...")
    customers = generate_customers()
    print("Generating sellers...")
    sellers = generate_sellers()
    print("Generating products...")
    products = generate_products(sellers)
    print("Generating orders...")
    orders = generate_orders(customers)
    print("Generating order_items...")
    order_items = generate_order_items(orders, products)

    customers.to_csv(cfg.OUTPUT_FILES["customers"], index=False)
    sellers.to_csv(cfg.OUTPUT_FILES["sellers"], index=False)
    products.to_csv(cfg.OUTPUT_FILES["products"], index=False)
    orders.to_csv(cfg.OUTPUT_FILES["orders"], index=False)
    order_items.to_csv(cfg.OUTPUT_FILES["order_items"], index=False)

    print("\nDone. Row counts:")
    print(f"  customers:    {len(customers):,}")
    print(f"  sellers:      {len(sellers):,}")
    print(f"  products:     {len(products):,}")
    print(f"  orders:       {len(orders):,}")
    print(f"  order_items:  {len(order_items):,}")
