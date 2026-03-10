import pandas as pd

df = pd.read_csv("../data/raw/pipeline_logs.csv")

threshold = df["Processing_Time"].mean() + 2*df["Processing_Time"].std()

anomalies = df[df["Processing_Time"] > threshold]

failures = df[df["Status"]=="Failed"]

anomalies.to_csv("../data/processed/processing_time_anomalies.csv",index=False)
failures.to_csv("../data/processed/pipeline_failures.csv",index=False)

print("Anomaly detection completed")
print("Processing anomalies:",len(anomalies))
print("Failed jobs:",len(failures))