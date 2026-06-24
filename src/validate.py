import pandas as pd

df = pd.read_csv(
    "data/processed/churn_data.csv"
)

print("=" * 50)
print("DATA VALIDATION REPORT")
print("=" * 50)

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nSummary Statistics:")
print(df.describe())