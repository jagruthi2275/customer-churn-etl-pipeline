import pandas as pd

from sklearn.preprocessing import LabelEncoder

df = pd.read_csv(
    "data/processed/churn_data.csv"
)

# Remove customer ID
df.drop("customerID", axis=1, inplace=True)

# Fix TotalCharges
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

df["TotalCharges"] = df["TotalCharges"].fillna(
    df["TotalCharges"].median()
)

# Encode categorical columns
encoders = {}

for col in df.select_dtypes(include="object").columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

df.to_csv(
    "data/processed/final_data.csv",
    index=False
)

print("Preprocessing Complete")
print(df.head())
print(df.dtypes)