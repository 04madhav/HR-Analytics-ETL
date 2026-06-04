
import sqlite3
import pandas as pd

conn = sqlite3.connect("../database/hr_analytics.db")

df = pd.read_sql(
    "SELECT * FROM employee_analytics",
    conn
)

print(df.head())
print("\nRows:", len(df))
print("\nColumns:", len(df.columns))