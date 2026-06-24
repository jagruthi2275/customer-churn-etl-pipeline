import pandas as pd

df = pd.read_csv(
    "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

print("Dataset Shape:", df.shape)

df.to_csv(
    "data/processed/churn_data.csv",
    index=False
)

print("Data Ingestion Successful!")
print(df.info())
print(df.isnull().sum())