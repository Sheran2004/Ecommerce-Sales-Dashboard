# 🌐 Streamlit Web App — Deployment Guide

This is a **bonus interactive web dashboard** (alternative/companion to the Power BI dashboard). It runs in the browser with live filters and Plotly charts.

## Run Locally

```bash
cd streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

Opens at `http://localhost:8501`

## Features
- KPI cards (Revenue, Profit, Orders, Margin, AOV)
- Sidebar filters: Region, Category, Customer Segment, Date Range, Order Status
- Monthly revenue trend, regional performance, top products
- Category profit margins, customer segmentation, order status
- Top states by revenue, top 10 customers table
- Raw data explorer

## Deploy for FREE (so you can share a live link)

### Option 1: Streamlit Community Cloud (Recommended)
1. Push this whole project to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub → "New app"
4. Select your repo → set:
   - **Main file path**: `streamlit_app/app.py`
5. Click Deploy → get a free public link like:
   `https://your-app-name.streamlit.app`
6. Add this link to your resume / GitHub README

### Option 2: Render / Railway
- Use `streamlit_app/requirements.txt`
- Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

## Resume Line (if deployed)
> Built and deployed an interactive Streamlit web dashboard for e-commerce sales analytics with live filtering, achieving real-time data exploration via Plotly visualizations. [Live Demo](your-link-here)
