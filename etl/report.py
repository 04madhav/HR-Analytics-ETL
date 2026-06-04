import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "../database/hr_analytics.db"
)

df = pd.read_sql(
    "SELECT * FROM employee_analytics",
    conn
)

df.to_excel(
    "../reports/hr_analytics_report.xlsx",
    index=False
)

print("Report Generated Successfully")

conn.close()