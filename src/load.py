import pandas as pd
import sqlite3

df = pd.read_csv(
    "data/processed/final_data.csv"
)

conn = sqlite3.connect(
    "database/churn.db"
)

df.to_sql(
    "customers",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Data Loaded Successfully!")