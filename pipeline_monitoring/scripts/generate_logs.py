import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)

rows = 5000

pipelines = ["Customer_ETL","Sales_ETL","Payments_ETL","Inventory_ETL"]
sources = ["CRM","POS","Gateway","Warehouse"]
targets = ["DataWarehouse","AnalyticsDB"]

data = []

start_date = datetime(2024,1,1)

for i in range(rows):

    pipeline = random.choice(pipelines)
    source = random.choice(sources)
    target = random.choice(targets)

    records = random.randint(1000,50000)

    processing_time = random.randint(10,200)

    status = random.choice(["Success","Success","Success","Failed"])

    date = start_date + timedelta(days=random.randint(0,365))

    error_flag = 1 if status=="Failed" else 0

    data.append([
        i+1,
        pipeline,
        source,
        target,
        records,
        processing_time,
        status,
        date,
        error_flag
    ])

df = pd.DataFrame(data,columns=[
    "Job_ID",
    "Pipeline_Name",
    "Source_System",
    "Target_System",
    "Records_Processed",
    "Processing_Time",
    "Status",
    "Execution_Date",
    "Error_Flag"
])

df.to_csv("../data/raw/pipeline_logs.csv",index=False)

print("Pipeline log dataset generated")