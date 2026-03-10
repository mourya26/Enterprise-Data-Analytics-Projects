import pandas as pd
from datetime import datetime

# load raw dataset
df = pd.read_csv("../data/raw/transactions.csv")

print("Initial dataset shape:", df.shape)

# ----------------------------
# 1 Convert date column
# ----------------------------

df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"], errors="coerce")

# ----------------------------
# 2 Handle missing values
# ----------------------------

missing_before = df.isnull().sum()

df["Payment_Type"].fillna("Unknown", inplace=True)

missing_after = df.isnull().sum()

# ----------------------------
# 3 Remove invalid amounts
# ----------------------------

invalid_amounts = df[df["Amount"] <= 0]

df = df[df["Amount"] > 0]

# ----------------------------
# 4 Remove duplicate transactions
# ----------------------------

duplicate_rows = df[df.duplicated(subset="Transaction_ID", keep=False)]

df = df.drop_duplicates(subset="Transaction_ID")

# ----------------------------
# 5 Standardize text columns
# ----------------------------

df["Payment_Type"] = df["Payment_Type"].str.strip().str.title()
df["Region"] = df["Region"].str.strip().str.title()
df["Order_Status"] = df["Order_Status"].str.strip().str.title()

# ----------------------------
# 6 Export cleaned dataset
# ----------------------------

df.to_csv("../data/processed/cleaned_transactions.csv", index=False)

print("Cleaning completed")
print("Final dataset shape:", df.shape)

print("\nSummary:")
print("Invalid amounts removed:", len(invalid_amounts))
print("Duplicate transactions removed:", len(duplicate_rows))
print("Missing values before cleaning:\n", missing_before)
print("Missing values after cleaning:\n", missing_after)