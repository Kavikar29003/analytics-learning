# Meridian Commerce — Analytics Portfolio

**Status:** 🟡 In Progress — SQL Apprenticeship & Analytics Portfolio

**Status:** 🟢 Phase 1 data live in PostgreSQL (staging + core schema). SQL learning underway.


This repository documents my journey to becoming a Data Analyst/Data Scientist through an apprenticeship-style learning approach. Rather than completing isolated tutorials, every project is built around a single fictional company—**Meridian Commerce**—so that each new skill builds upon previous work.

---

# Business Scenario

**Meridian Commerce** is a fictional e-commerce marketplace (similar to Flipkart, Meesho, and Amazon Marketplace) operating primarily in India with a small UK pilot.

Revenue comes from:

- Seller commissions
- Seller subscription plans
- Advertising revenue
- Delivery fee pass-through

As the company's Data Analyst, every SQL query, dashboard, Python notebook, and business recommendation is based on realistic stakeholder requests from Marketing, Finance, Product, Operations, and Customer Success.

---

<<<<<<< HEAD
# Repository Structure
=======
## 2. Data Warehouse — Build Log

The schema grows one migration at a time, matching what the current module
actually needs — the same way a real company's warehouse evolves.

| Migration | Tables added | Module | Status |
|---|---|---|---|
| `000_staging_tables.sql` | *_raw versions of all Phase 1 tables (unconstrained) | Foundations | Live |
| `001_core_tables.sql` | customers, sellers, products, orders, order_items | Foundations | Live |
| `002_...` | deliveries | Operations module | Planned |
| `003_...` | marketing_campaigns | Marketing module | Planned |
| `004_...` | returns | Returns/Refunds module | Planned |
| `005_...` | payments | Finance module | Planned |
| `006_...` | customer_support_tickets | CS/Retention module | Planned |
| `007_...` | website_events | Funnel/Product Analytics module | Planned |
| `008_...` | ab_tests | Experimentation module | Planned |
| `009_...` | inventory, warehouses | Ops/Supply Chain module | Planned |

### Phase 1 schema (current)

```
customers ──< orders ──< order_items >── products ──> sellers
```

Full Mermaid ER diagram will replace this once we have 3+ migrations — worth
doing once there's enough structure for it to be informative rather than
just five boxes.

Each table's business owner, purpose, and known data-quality issues are
documented directly as comments in its migration file — see
`sql/schema/001_core_tables.sql`.

---

## 3. KPIs Tracked (living list — grows with the schema)

| KPI | Definition | Table(s) needed |
|---|---|---|
| GMV | Gross value of all orders before returns/cancellations | orders, order_items |
| Net Revenue | GMV minus cancelled/refunded value | orders, order_items |
| AOV | Average Order Value | orders, order_items |
| Order Conversion Rate | needs website_events — Module 007 | — |
| Repeat Purchase Rate | needs 2+ orders per customer over time | orders |
| Delivery SLA % | needs deliveries — Module 002 | — |
| Seller Churn Rate | needs subscription history over time | sellers |
| Marketing ROI | needs marketing_campaigns — Module 003 | — |

---

## 4. SQL Analysis
Populated as each project is completed — see `/projects/project01/` for work in progress.

## 5. Dashboards
Added once we reach the Power BI / Tableau modules.

## 6. Insights & Recommendations
Added per-project, then rolled up here as an executive summary once Phase 1 is complete.

## 7. Limitations & Future Improvements
Tracked continuously — see the "Limitations" section of each project.

---

## Repo structure
>>>>>>> fdf22f8 (feat: generate Phase 1 dataset and load into PostgreSQL)

```
analytics-learning/
├── sql/
│   └── schema/
│       └── create_tables.sql
├── python/
│   └── generator/
├── datasets/
├── projects/
│   └── project01/
├── notes/
├── journal/
├── documentation/
├── github/
├── resume/
├── interview/
├── powerbi/
└── tableau/
```

---

# Current Progress

## Environment

- ✅ Git configured
- ✅ GitHub repository connected
- ✅ PostgreSQL installed
- ✅ pgAdmin configured
- ✅ VS Code configured

---

## Database

- ✅ Phase 1 schema created
- ✅ Core tables designed
- ✅ Staging tables created

Current schema:

```
customers
      │
      ▼
orders
      │
      ▼
order_items
      │
      ▼
products
      │
      ▼
sellers
```

---

## SQL Learning Progress

### Module 1

- SQL Aggregation
- COUNT()
- COUNT(DISTINCT)
- GROUP BY
- ORDER BY
- SUM
- AVG
- MIN
- MAX
- HAVING
- DATE_TRUNC()
- Data Validation
- Staging Tables

Completed exercises:

- Monthly order trend
- Duplicate detection
- Impossible date detection
- Order status percentage analysis

---

## KPIs (Growing)

Current KPIs include:

- GMV
- Net Revenue
- Average Order Value
- Delivery SLA
- Marketing ROI
- Repeat Purchase Rate
- Seller Churn Rate

More KPIs will be added as the warehouse expands.

---

## Projects

### Project 01

Business Problem:

Validate transactional data before presenting revenue insights to Marketing.

Current work includes:

- Data validation queries
- Duplicate detection
- Monthly trend analysis
- Status breakdown
- Business recommendations

---

## Learning Philosophy

This repository is **not** a tutorial dump.

Every commit represents:

- a business problem,
- the SQL/Python concepts learned,
- the solution attempted independently,
- mentor review,
- and improvements made.

The goal is to demonstrate real analytical thinking rather than simply producing code.

---

## Future Roadmap

Upcoming modules include:

- SQL JOINs
- Window Functions
- CTEs
- Subqueries
- Data Cleaning
- Python (Pandas)
- Exploratory Data Analysis
- Power BI
- Tableau
- A/B Testing
- Product Analytics
- Marketing Analytics
- End-to-end Portfolio Projects

---

## Build Log

| Module | Status |
|---------|--------|
| Git & Environment Setup | ✅ |
| PostgreSQL Setup | ✅ |
| Database Schema | ✅ |
| SQL Aggregation | ✅ |
| SQL Validation | ✅ |
| SQL JOINs | 🔄 Next |

---

## Author

**Kajal Kumari**

Building a complete Data Analytics portfolio through real business scenarios and project-based learning.