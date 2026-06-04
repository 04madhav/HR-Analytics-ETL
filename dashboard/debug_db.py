import sqlite3
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

db_path = os.path.join(
    BASE_DIR,
    "database",
    "hr_analytics.db"
)

print("Database Path:")
print(db_path)

conn = sqlite3.connect(db_path)

cursor = conn.cursor()

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
""")

print("Tables:")
print(cursor.fetchall())

conn.close()