import pandas as pd
from datetime import datetime

# load cleaned dataset
df = pd.read_csv("../data/processed/cleaned_transactions.csv")
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])

results = {}

# ----------------------------
# 1 Completeness Check
# ----------------------------

missing_values = df.isnull().sum()

results["missing_values"] = missing_values

# ----------------------------
# 2 Uniqueness Check
# ----------------------------

duplicate_ids = df["Transaction_ID"].duplicated().sum()

results["duplicate_transaction_ids"] = duplicate_ids

# ----------------------------
# 3 Validity Check
# ----------------------------

invalid_amounts = df[df["Amount"] <= 0]

results["invalid_amount_records"] = len(invalid_amounts)

# ----------------------------
# 4 Consistency Check
# ----------------------------

valid_payment_types = ["Upi","Card","Cash","Netbanking","Unknown"]

inconsistent_payment_types = df[~df["Payment_Type"].isin(valid_payment_types)]

results["inconsistent_payment_types"] = len(inconsistent_payment_types)

# ----------------------------
# 5 Timeliness Check
# ----------------------------

today = pd.Timestamp(datetime.today())

future_transactions = df[df["Transaction_Date"] > today]

results["future_transactions"] = len(future_transactions)

# ----------------------------
# Print Results
# ----------------------------

print("\nDATA QUALITY VALIDATION RESULTS\n")

for k,v in results.items():
    print(k,":",v)

# ----------------------------
# Export summary
# ----------------------------

summary = pd.DataFrame(list(results.items()),columns=["Check","Result"])

summary.to_csv("../data/processed/data_quality_summary.csv",index=False)

print("\nValidation summary exported.")