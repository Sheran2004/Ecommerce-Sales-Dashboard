import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

N_ORDERS = 5000
START_DATE = datetime(2022, 1, 1)
END_DATE   = datetime(2024, 12, 31)

CATEGORIES = {
    'Electronics':    {'products': ['Laptop','Smartphone','Tablet','Headphones','Smartwatch','Camera'],       'price_range':(5000,80000), 'margin':(0.10,0.25)},
    'Clothing':       {'products': ['T-Shirt','Jeans','Saree','Kurta','Jacket','Dress'],                     'price_range':(300,5000),   'margin':(0.35,0.60)},
    'Home & Kitchen': {'products': ['Mixer','Cookware Set','Bedsheet','Curtains','Air Purifier','Iron'],      'price_range':(500,15000),  'margin':(0.20,0.40)},
    'Books':          {'products': ['Fiction Novel','UPSC Guide','Engineering Textbook','Self-Help','Comics'],'price_range':(150,1500),   'margin':(0.25,0.45)},
    'Sports':         {'products': ['Cricket Bat','Yoga Mat','Dumbbells','Running Shoes','Cycle'],            'price_range':(400,12000),  'margin':(0.20,0.38)},
    'Beauty':         {'products': ['Face Cream','Perfume','Hair Serum','Lipstick','Sunscreen'],              'price_range':(200,3000),   'margin':(0.40,0.65)},
}

REGIONS = ['North','South','East','West','Central']
STATES = {
    'North':   ['Delhi','Uttar Pradesh','Punjab','Haryana','Himachal Pradesh'],
    'South':   ['Tamil Nadu','Karnataka','Kerala','Andhra Pradesh','Telangana'],
    'East':    ['West Bengal','Odisha','Bihar','Jharkhand','Assam'],
    'West':    ['Maharashtra','Gujarat','Rajasthan','Goa','Madhya Pradesh'],
    'Central': ['Chhattisgarh','Uttarakhand','Manipur','Meghalaya','Nagaland'],
}
CITIES = {
    'Delhi':'Delhi','Uttar Pradesh':'Lucknow','Punjab':'Chandigarh','Haryana':'Gurugram','Himachal Pradesh':'Shimla',
    'Tamil Nadu':'Chennai','Karnataka':'Bengaluru','Kerala':'Kochi','Andhra Pradesh':'Visakhapatnam','Telangana':'Hyderabad',
    'West Bengal':'Kolkata','Odisha':'Bhubaneswar','Bihar':'Patna','Jharkhand':'Ranchi','Assam':'Guwahati',
    'Maharashtra':'Mumbai','Gujarat':'Ahmedabad','Rajasthan':'Jaipur','Goa':'Panaji','Madhya Pradesh':'Bhopal',
    'Chhattisgarh':'Raipur','Uttarakhand':'Dehradun','Manipur':'Imphal','Meghalaya':'Shillong','Nagaland':'Kohima',
}
PAYMENT  = ['Credit Card','Debit Card','UPI','Net Banking','Cash on Delivery','EMI']
SHIP     = ['Standard','Express','Same Day']
STATUS   = ['Delivered','Returned','Cancelled','Pending']
STATUS_W = [0.78,0.10,0.08,0.04]
SEGMENTS = ['New Customer','Returning Customer','Premium Customer','Wholesale']
SEG_W    = [0.30,0.45,0.15,0.10]

def random_date(start, end):
    return start + timedelta(days=random.randint(0,(end-start).days))

# Orders table
customer_ids = [f'CUST{str(i).zfill(5)}' for i in range(1,2001)]
rows = []
for i in range(1, N_ORDERS+1):
    cat   = random.choice(list(CATEGORIES.keys()))
    info  = CATEGORIES[cat]
    prod  = random.choice(info['products'])
    region= random.choice(REGIONS)
    state = random.choice(STATES[region])
    city  = CITIES[state]
    qty   = random.choices([1,2,3,4,5], weights=[45,25,15,10,5])[0]
    base_price  = round(random.uniform(*info['price_range']),2)
    discount    = round(random.choice([0,0,0,5,10,15,20,25])/100,2)
    sale_price  = round(base_price*(1-discount),2)
    margin_pct  = round(random.uniform(*info['margin']),4)
    cost        = round(sale_price*(1-margin_pct),2)
    profit      = round((sale_price-cost)*qty,2)
    revenue     = round(sale_price*qty,2)
    order_date  = random_date(START_DATE,END_DATE)
    ship_date   = order_date + timedelta(days=random.randint(1,7))
    cust_id     = random.choice(customer_ids)
    status      = random.choices(STATUS, weights=STATUS_W)[0]
    segment     = random.choices(SEGMENTS, weights=SEG_W)[0]
    rows.append({
        'Order_ID':         f'ORD{str(i).zfill(6)}',
        'Order_Date':       order_date.strftime('%Y-%m-%d'),
        'Ship_Date':        ship_date.strftime('%Y-%m-%d'),
        'Customer_ID':      cust_id,
        'Customer_Segment': segment,
        'Category':         cat,
        'Sub_Category':     prod,
        'Product_Name':     f'{prod} - {random.choice(["Pro","Plus","Lite","Standard","Premium"])}',
        'Region':           region,
        'State':            state,
        'City':             city,
        'Quantity':         qty,
        'Unit_Price':       base_price,
        'Discount_Pct':     int(discount*100),
        'Sale_Price':       sale_price,
        'Cost_Price':       cost,
        'Revenue':          revenue,
        'Profit':           profit,
        'Profit_Margin_%':  round(margin_pct*100,2),
        'Payment_Method':   random.choice(PAYMENT),
        'Shipping_Type':    random.choice(SHIP),
        'Order_Status':     status,
        'Rating':           round(random.uniform(2.5,5.0),1) if status=='Delivered' else None,
    })

df = pd.DataFrame(rows)
df.to_csv('data/orders.csv', index=False)
print(f"orders.csv    → {len(df)} rows")

# Customers table
cust_rows = []
for cid in customer_ids:
    region = random.choice(REGIONS)
    state  = random.choice(STATES[region])
    cust_rows.append({
        'Customer_ID':   cid,
        'Customer_Name': f'Customer {cid}',
        'Email':         f'{cid.lower()}@email.com',
        'Region':        region,
        'State':         state,
        'City':          CITIES[state],
        'Segment':       random.choices(SEGMENTS,weights=SEG_W)[0],
        'Join_Date':     random_date(datetime(2020,1,1),datetime(2022,12,31)).strftime('%Y-%m-%d'),
        'Age_Group':     random.choice(['18-25','26-35','36-45','46-55','55+']),
        'Gender':        random.choice(['Male','Female','Other']),
    })
cdf = pd.DataFrame(cust_rows)
cdf.to_csv('data/customers.csv', index=False)
print(f"customers.csv → {len(cdf)} rows")

# Returns table
returned = df[df['Order_Status']=='Returned'][['Order_ID','Customer_ID','Category','Revenue']].copy()
returned['Return_Date']   = [random_date(datetime(2022,3,1),END_DATE).strftime('%Y-%m-%d') for _ in range(len(returned))]
returned['Return_Reason'] = [random.choice(['Defective','Wrong Item','Not as Described','Changed Mind','Better Price Found']) for _ in range(len(returned))]
returned['Refund_Amount'] = (returned['Revenue'] * 0.9).round(2)
returned.to_csv('data/returns.csv', index=False)
print(f"returns.csv   → {len(returned)} rows")
print("\n✅ All 3 datasets generated successfully!")
