"""
E-Commerce Sales Analysis - EDA Script
Generates key business insights and visualizations for the Power BI dashboard project.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ─── LOAD DATA ─────────────────────────────────────────────
orders    = pd.read_csv('data/orders.csv', parse_dates=['Order_Date', 'Ship_Date'])
customers = pd.read_csv('data/customers.csv')
returns   = pd.read_csv('data/returns.csv')

delivered = orders[orders['Order_Status'] == 'Delivered']

print("="*60)
print("E-COMMERCE SALES — EXPLORATORY DATA ANALYSIS")
print("="*60)

# ─── 1. OVERVIEW ───────────────────────────────────────────
total_revenue = delivered['Revenue'].sum()
total_profit  = delivered['Profit'].sum()
total_orders  = delivered['Order_ID'].nunique()
margin_pct    = (total_profit / total_revenue) * 100

print(f"\n📊 OVERVIEW")
print(f"Total Revenue   : ₹{total_revenue:,.2f}")
print(f"Total Profit    : ₹{total_profit:,.2f}")
print(f"Total Orders    : {total_orders:,}")
print(f"Profit Margin   : {margin_pct:.2f}%")
print(f"Avg Order Value : ₹{delivered['Revenue'].mean():,.2f}")

# ─── 2. MONTHLY SALES TREND ───────────────────────────────
delivered['Order_Month'] = delivered['Order_Date'].dt.to_period('M')
monthly = delivered.groupby('Order_Month')['Revenue'].sum()

plt.figure()
monthly.plot(kind='line', marker='o', color='#2E86AB')
plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
plt.ylabel('Revenue (₹)')
plt.xlabel('Month')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('python/01_monthly_revenue_trend.png', dpi=120)
plt.close()
print("\n✅ Saved: 01_monthly_revenue_trend.png")

# ─── 3. REGIONAL PERFORMANCE ──────────────────────────────
regional = delivered.groupby('Region')[['Revenue', 'Profit']].sum().sort_values('Revenue', ascending=False)

plt.figure()
regional.plot(kind='bar', color=['#2E86AB', '#A23B72'])
plt.title('Revenue & Profit by Region', fontsize=14, fontweight='bold')
plt.ylabel('Amount (₹)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('python/02_regional_performance.png', dpi=120)
plt.close()
print("✅ Saved: 02_regional_performance.png")

# ─── 4. TOP 10 PRODUCTS ────────────────────────────────────
top_products = delivered.groupby('Sub_Category')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure()
top_products.plot(kind='barh', color='#F18F01')
plt.title('Top 10 Products by Revenue', fontsize=14, fontweight='bold')
plt.xlabel('Revenue (₹)')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('python/03_top_products.png', dpi=120)
plt.close()
print("✅ Saved: 03_top_products.png")

# ─── 5. CATEGORY PROFIT MARGIN ─────────────────────────────
cat_margin = delivered.groupby('Category').apply(
    lambda x: (x['Profit'].sum() / x['Revenue'].sum()) * 100
).sort_values(ascending=False)

plt.figure()
cat_margin.plot(kind='bar', color='#3B8686')
plt.title('Profit Margin % by Category', fontsize=14, fontweight='bold')
plt.ylabel('Profit Margin (%)')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('python/04_category_margin.png', dpi=120)
plt.close()
print("✅ Saved: 04_category_margin.png")

# ─── 6. CUSTOMER SEGMENTATION ─────────────────────────────
seg_revenue = delivered.groupby('Customer_Segment')['Revenue'].sum().sort_values(ascending=False)

plt.figure()
plt.pie(seg_revenue, labels=seg_revenue.index, autopct='%1.1f%%',
        colors=['#2E86AB','#A23B72','#F18F01','#3B8686'], startangle=90)
plt.title('Revenue Share by Customer Segment', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('python/05_customer_segmentation.png', dpi=120)
plt.close()
print("✅ Saved: 05_customer_segmentation.png")

# ─── 7. ORDER STATUS BREAKDOWN ─────────────────────────────
status_counts = orders['Order_Status'].value_counts()

plt.figure()
status_counts.plot(kind='bar', color='#C73E1D')
plt.title('Order Status Distribution', fontsize=14, fontweight='bold')
plt.ylabel('Number of Orders')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('python/06_order_status.png', dpi=120)
plt.close()
print("✅ Saved: 06_order_status.png")

# ─── KEY INSIGHTS SUMMARY ──────────────────────────────────
print("\n" + "="*60)
print("📌 KEY BUSINESS INSIGHTS")
print("="*60)
print(f"1. Top performing region : {regional.index[0]} (₹{regional.iloc[0]['Revenue']:,.0f})")
print(f"2. Best-selling product   : {top_products.index[0]} (₹{top_products.iloc[0]:,.0f})")
print(f"3. Highest margin category: {cat_margin.index[0]} ({cat_margin.iloc[0]:.1f}%)")
print(f"4. Top revenue segment    : {seg_revenue.index[0]} ({seg_revenue.iloc[0]/total_revenue*100:.1f}% of revenue)")
print(f"5. Return rate            : {(orders['Order_Status']=='Returned').mean()*100:.1f}%")
print(f"6. Cancellation rate      : {(orders['Order_Status']=='Cancelled').mean()*100:.1f}%")

print("\n✅ EDA Complete! All charts saved in python/ folder.")
