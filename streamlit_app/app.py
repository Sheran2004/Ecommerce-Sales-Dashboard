"""
E-Commerce Sales Analytics Dashboard - Streamlit App
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="E-Commerce Sales Dashboard", page_icon="📊", layout="wide")

# ─── LOAD DATA ─────────────────────────────────────────────
@st.cache_data
def load_data():
    orders = pd.read_csv("data/orders.csv", parse_dates=["Order_Date", "Ship_Date"])
    customers = pd.read_csv("data/customers.csv")
    returns = pd.read_csv("data/returns.csv")
    return orders, customers, returns

orders, customers, returns = load_data()

# ─── SIDEBAR FILTERS ───────────────────────────────────────
st.sidebar.title("🔍 Filters")

regions = st.sidebar.multiselect("Region", options=orders["Region"].unique(), default=orders["Region"].unique())
categories = st.sidebar.multiselect("Category", options=orders["Category"].unique(), default=orders["Category"].unique())
segments = st.sidebar.multiselect("Customer Segment", options=orders["Customer_Segment"].unique(), default=orders["Customer_Segment"].unique())

date_min, date_max = orders["Order_Date"].min(), orders["Order_Date"].max()
date_range = st.sidebar.date_input("Order Date Range", value=(date_min, date_max), min_value=date_min, max_value=date_max)

status_filter = st.sidebar.selectbox("Order Status", options=["All", "Delivered", "Returned", "Cancelled", "Pending"])

# ─── APPLY FILTERS ─────────────────────────────────────────
df = orders[
    (orders["Region"].isin(regions)) &
    (orders["Category"].isin(categories)) &
    (orders["Customer_Segment"].isin(segments)) &
    (orders["Order_Date"] >= pd.to_datetime(date_range[0])) &
    (orders["Order_Date"] <= pd.to_datetime(date_range[1]))
]

if status_filter != "All":
    df = df[df["Order_Status"] == status_filter]

delivered = df[df["Order_Status"] == "Delivered"]

# ─── HEADER ────────────────────────────────────────────────
st.title("📊 E-Commerce Sales Analytics Dashboard")
st.markdown("Interactive dashboard for sales, profit, regional & customer analysis")

# ─── KPI CARDS ─────────────────────────────────────────────
total_revenue = delivered["Revenue"].sum()
total_profit = delivered["Profit"].sum()
total_orders = delivered["Order_ID"].nunique()
margin = (total_profit / total_revenue * 100) if total_revenue else 0
aov = delivered["Revenue"].mean() if len(delivered) else 0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Profit Margin", f"{margin:.1f}%")
col5.metric("Avg Order Value", f"₹{aov:,.0f}")

st.divider()

# ─── ROW 1: TREND + REGION ─────────────────────────────────
c1, c2 = st.columns(2)

with c1:
    monthly = delivered.groupby(delivered["Order_Date"].dt.to_period("M"))["Revenue"].sum().reset_index()
    monthly["Order_Date"] = monthly["Order_Date"].astype(str)
    fig = px.line(monthly, x="Order_Date", y="Revenue", title="Monthly Revenue Trend", markers=True)
    st.plotly_chart(fig, use_container_width=True)

with c2:
    regional = delivered.groupby("Region")[["Revenue", "Profit"]].sum().reset_index()
    fig = px.bar(regional, x="Region", y=["Revenue", "Profit"], barmode="group", title="Revenue & Profit by Region")
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 2: TOP PRODUCTS + CATEGORY MARGIN ─────────────────
c3, c4 = st.columns(2)

with c3:
    top_products = delivered.groupby("Sub_Category")["Revenue"].sum().sort_values(ascending=False).head(10).reset_index()
    fig = px.bar(top_products, x="Revenue", y="Sub_Category", orientation="h", title="Top 10 Products by Revenue")
    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig, use_container_width=True)

with c4:
    cat_data = delivered.groupby("Category")[["Revenue", "Profit"]].sum().reset_index()
    cat_data["Margin %"] = (cat_data["Profit"] / cat_data["Revenue"] * 100).round(2)
    fig = px.bar(cat_data.sort_values("Margin %", ascending=False), x="Category", y="Margin %",
                  title="Profit Margin % by Category", color="Margin %", color_continuous_scale="Tealgrn")
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 3: CUSTOMER SEGMENTATION + ORDER STATUS ───────────
c5, c6 = st.columns(2)

with c5:
    seg_data = delivered.groupby("Customer_Segment")["Revenue"].sum().reset_index()
    fig = px.pie(seg_data, names="Customer_Segment", values="Revenue", title="Revenue by Customer Segment", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

with c6:
    status_data = df["Order_Status"].value_counts().reset_index()
    status_data.columns = ["Order_Status", "Count"]
    fig = px.bar(status_data, x="Order_Status", y="Count", title="Order Status Distribution",
                  color="Order_Status")
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 4: STATE MAP + TOP CUSTOMERS ──────────────────────
c7, c8 = st.columns(2)

with c7:
    state_data = delivered.groupby("State")["Revenue"].sum().sort_values(ascending=False).head(10).reset_index()
    fig = px.bar(state_data, x="State", y="Revenue", title="Top 10 States by Revenue", color="Revenue",
                  color_continuous_scale="Blues")
    st.plotly_chart(fig, use_container_width=True)

with c8:
    top_cust = delivered.groupby("Customer_ID")["Revenue"].sum().sort_values(ascending=False).head(10).reset_index()
    top_cust = top_cust.merge(customers[["Customer_ID", "Customer_Name", "Segment"]], on="Customer_ID", how="left")
    st.subheader("Top 10 Customers by Spend")
    st.dataframe(top_cust[["Customer_Name", "Segment", "Revenue"]], use_container_width=True, hide_index=True)

# ─── RAW DATA ──────────────────────────────────────────────
with st.expander("📋 View Filtered Raw Data"):
    st.dataframe(df, use_container_width=True)

st.divider()
st.caption("Built by Mohammad Sheran Asgar | E-Commerce Sales Analytics Project")
