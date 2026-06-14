# Power BI Dashboard — Build Guide

This guide walks you through building the interactive Power BI dashboard using the provided datasets.

## Step 1: Import Data
1. Open **Power BI Desktop**
2. **Get Data → Text/CSV** → import:
   - `data/orders.csv`
   - `data/customers.csv`
   - `data/returns.csv`
3. Click **Transform Data** to open Power Query Editor

## Step 2: Data Cleaning (Power Query)
- Set correct data types:
  - `Order_Date`, `Ship_Date`, `Join_Date`, `Return_Date` → Date
  - `Revenue`, `Profit`, `Unit_Price`, `Sale_Price`, `Cost_Price` → Decimal Number
  - `Quantity`, `Discount_Pct` → Whole Number
- Remove duplicates if any (Home → Remove Rows → Remove Duplicates)
- Close & Apply

## Step 3: Build Relationships (Model View)
- `orders[Customer_ID]` → `customers[Customer_ID]` (Many-to-One)
- `orders[Order_ID]` → `returns[Order_ID]` (One-to-One/Many)

## Step 4: Create Date Table (DAX)
```dax
DateTable = CALENDAR(MIN(orders[Order_Date]), MAX(orders[Order_Date]))

Year = YEAR(DateTable[Date])
Month = FORMAT(DateTable[Date], "MMM YYYY")
MonthNum = MONTH(DateTable[Date])
Quarter = "Q" & QUARTER(DateTable[Date])
```
Mark this as a **Date Table** (Model view → right-click → Mark as Date Table).

## Step 5: Key DAX Measures
```dax
Total Revenue = SUM(orders[Revenue])

Total Profit = SUM(orders[Profit])

Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0)

Total Orders = DISTINCTCOUNT(orders[Order_ID])

Avg Order Value = DIVIDE([Total Revenue], [Total Orders], 0)

Returning Customer Revenue =
CALCULATE([Total Revenue], orders[Customer_Segment] = "Returning Customer")

Return Rate =
DIVIDE(
    CALCULATE(COUNTROWS(orders), orders[Order_Status] = "Returned"),
    COUNTROWS(orders)
)

YoY Revenue Growth % =
VAR CurrYear = [Total Revenue]
VAR PrevYear = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(DateTable[Date]))
RETURN DIVIDE(CurrYear - PrevYear, PrevYear)
```

## Step 6: Dashboard Pages

### Page 1 — Executive Summary
- KPI Cards: Total Revenue, Total Profit, Total Orders, Profit Margin %, AOV
- Line chart: Monthly Revenue Trend
- Map visual: Revenue by State
- Donut chart: Revenue by Region

### Page 2 — Product Analysis
- Bar chart: Top 10 Products by Revenue
- Bar chart: Profit Margin % by Category
- Treemap: Revenue by Category & Sub-Category
- Table: Product-wise Revenue, Profit, Units Sold (with conditional formatting)

### Page 3 — Customer Analytics
- Pie chart: Revenue by Customer Segment
- Bar chart: Revenue by Age Group
- Table: Top 10 Customers by Spend
- Slicer: Gender, Region, Segment

### Page 4 — Operations
- Bar chart: Order Status Breakdown
- Bar chart: Return Reasons
- Stacked column: Payment Method usage
- Card: Avg Processing Days by Shipping Type

## Step 7: Add Interactivity
- Add **Slicers**: Date range, Region, Category, Customer Segment
- Enable **Cross-filtering** between visuals (Format → Edit Interactions)
- Add **Drill-through** page: Click a region → see state-level detail
- Add **Tooltips**: Hover over product bar → show profit margin

## Step 8: Formatting
- Use a consistent color theme (View → Themes)
- Add title, page navigation buttons
- Set background to light gray/white for professional look

## Step 9: Publish
- File → Publish → Publish to Power BI Service (optional)
- Export key visuals as images for `screenshots/` folder (for GitHub README)

## Step 10: Export Screenshots for GitHub
Take screenshots of each dashboard page and save them in:
`screenshots/page1_overview.png`, `screenshots/page2_products.png`, etc.
These will be referenced in the main README.md
