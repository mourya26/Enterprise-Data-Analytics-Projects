import pandas as pd

df = pd.read_csv("../data/raw/pipeline_logs.csv")

# success rate
total_jobs = len(df)
success_jobs = len(df[df["Status"]=="Success"])

success_rate = success_jobs / total_jobs

# average processing time
avg_time = df["Processing_Time"].mean()

# total records processed
total_records = df["Records_Processed"].sum()

summary = pd.DataFrame({
    "Metric":[
        "Total Jobs",
        "Success Jobs",
        "Success Rate",
        "Average Processing Time",
        "Total Records Processed"
    ],
    "Value":[
        total_jobs,
        success_jobs,
        success_rate,
        avg_time,
        total_records
    ]
})

summary.to_csv("../data/processed/pipeline_metrics.csv",index=False)

print(summary)