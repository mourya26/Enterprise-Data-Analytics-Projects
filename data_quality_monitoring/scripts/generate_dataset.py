import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)

rows = 10000

customer_ids = [f"C{100+i}" for i in range(200)]
payment_types = ["UPI", "Card", "Cash", "NetBanking"]
regions = ["North", "South", "East", "West"]
order_status = ["Completed", "Pending", "Cancelled"]

data = []

start_date = datetime(2024,1,1)

for i in range(rows):
    
    transaction_id = 1000 + i
    
    customer = random.choice(customer_ids)
    
    date = start_date + timedelta(days=random.randint(0,365))
    
    amount = round(random.uniform(100,5000),2)
    
    payment = random.choice(payment_types)
    
    region = random.choice(regions)
    
    status = random.choice(order_status)
    
    data.append([
        transaction_id,
        customer,
        date,
        amount,
        payment,
        region,
        status
    ])

df = pd.DataFrame(data, columns=[
    "Transaction_ID",
    "Customer_ID",
    "Transaction_Date",
    "Amount",
    "Payment_Type",
    "Region",
    "Order_Status"
])

# introduce duplicates
df.loc[5,"Transaction_ID"] = df.loc[4,"Transaction_ID"]

# introduce missing values
df.loc[10,"Payment_Type"] = None

# introduce invalid amount
df.loc[20,"Amount"] = -100

df.to_csv("../data/raw/transactions.csv", index=False)

print("Dataset generated successfully")