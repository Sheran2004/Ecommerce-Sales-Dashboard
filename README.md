# 📊 E-Commerce Sales Analytics Dashboard

An end-to-end data analytics project analyzing e-commerce sales performance, profitability, regional trends, and customer behavior using **SQL, Python, and Power BI**.

![Status](https://img.shields.io/badge/status-completed-brightgreen)
![Tech](https://img.shields.io/badge/tech-PowerBI%20%7C%20SQL%20%7C%20Python-blue)

---

## 📌 Project Overview

This project simulates a real-world e-commerce business dataset (5,000 orders, 2,000 customers across India) and builds a complete analytics pipeline:

1. **Data Generation** — Realistic synthetic dataset (Python/Pandas)
2. **SQL Analysis** — 15 business-critical queries (sales, profit, regions, customers)
3. **EDA & Visualization** — Python (Pandas, Matplotlib, Seaborn)
4. **Interactive Dashboard** — Power BI with 4 dashboard pages

---

## 🎯 Business Questions Answered

- What are the overall sales and profit trends over time?
- Which regions and states generate the most revenue?
- What are the top-performing products and categories?
- How profitable is each product category?
- How do different customer segments contribute to revenue?
- What's the impact of discounts on profit margins?
- What are the major reasons for product returns?

---

## 📁 Project Structure

```
ecommerce-sales-dashboard/
├── data/
│   ├── orders.csv          # 5,000 order records
│   ├── customers.csv       # 2,000 customer records
│   ├── returns.csv         # 480 return records
│   └── ecommerce.db         # SQLite database (all 3 tables)
├── sql/
│   └── analysis_queries.sql # 15 SQL analysis queries
├── python/
│   ├── generate_data.py     # Dataset generation script
│   ├── eda_analysis.py      # EDA & chart generation
│   └── *.png                # Generated visualizations
├── powerbi/
│   └── POWERBI_GUIDE.md     # Step-by-step dashboard build guide
├── streamlit_app/           # Bonus: Live interactive web dashboard
│   ├── app.py
│   ├── requirements.txt
│   └── DEPLOY_GUIDE.md
├── screenshots/             # Power BI dashboard screenshots
└── README.md
```

## 🌐 Live Demo (Bonus Web App)

A bonus interactive Streamlit dashboard is included with live filters (Region, Category, Date Range, Customer Segment).

```bash
cd streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

See `streamlit_app/DEPLOY_GUIDE.md` to deploy it for free and get a shareable live link.

---

## 🔍 Key Insights

| Metric | Value |
|---|---|
| Total Revenue | ₹7.38 Crore |
| Total Profit | ₹1.67 Crore |
| Overall Profit Margin | 22.6% |
| Total Delivered Orders | 3,901 |
| Average Order Value | ₹18,933 |
| Top Region | South (₹1.76 Cr revenue) |
| Best-Selling Product | Laptop (₹91 Lakh revenue) |
| Highest Margin Category | Beauty (52.3%) |
| Top Revenue Segment | Returning Customers (48.5%) |
| Return Rate | 9.6% |

---

## 📈 Visualizations

| Monthly Revenue Trend | Regional Performance |
|---|---|
| ![Monthly Trend](python/01_monthly_revenue_trend.png) | ![Regional](python/02_regional_performance.png) |

| Top 10 Products | Category Profit Margin |
|---|---|
| ![Top Products](python/03_top_products.png) | ![Margin](python/04_category_margin.png) |

| Customer Segmentation | Order Status |
|---|---|
| ![Segmentation](python/05_customer_segmentation.png) | ![Status](python/06_order_status.png) |

---

## 🛠️ Tech Stack

- **Power BI** — Interactive dashboard, DAX measures, drill-through
- **Streamlit + Plotly** — Bonus live web dashboard with filters
- **SQL (SQLite)** — Data analysis queries, joins, aggregations
- **Python** — Pandas, NumPy, Matplotlib, Seaborn for EDA
- **Excel/CSV** — Data source format

---

## 🚀 How to Run

```bash
# 1. Generate the dataset
cd python
python generate_data.py

# 2. Run EDA and generate charts
python eda_analysis.py

# 3. Load CSVs into Power BI Desktop
# Follow powerbi/POWERBI_GUIDE.md for dashboard build steps
```

---

## 📊 Dashboard Pages (Power BI)

1. **Executive Summary** — KPIs, revenue trend, regional map
2. **Product Analysis** — Top products, category profitability, treemap
3. **Customer Analytics** — Segmentation, age groups, top customers
4. **Operations** — Order status, returns analysis, payment methods

*(See `powerbi/POWERBI_GUIDE.md` for full DAX measures and build steps)*

---

## 👤 Author

**Mohammad Sheran Asgar**
B.Tech CSE, Noida Institute of Engineering and Technology (NIET)

---

## 📄 Resume Bullet Points

- Built an interactive Power BI dashboard analyzing **₹7.38 Cr** in e-commerce sales across 5,000 orders, identifying regional trends, profit margins, and top-performing products.
- Wrote 15+ SQL queries to extract business insights on sales trends, customer segmentation, and return patterns from a relational dataset.
- Performed EDA using Python (Pandas, Matplotlib, Seaborn) to visualize revenue trends, category-wise profitability, and customer behavior.
- Identified that returning customers contribute **48.5%** of total revenue, informing retention-focused business recommendations.
