import sqlite3
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database path
DB_FILE = BASE_DIR / "database" / "travel.db"

# Connect to SQLite
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

print("=" * 60)
print("Database Connected Successfully")
print("=" * 60)

# Test 1 — Show All Tables
cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type='table';
""")

tables = cursor.fetchall()
print("\nTables in Database:")
print(tables)

# Test 2 — Count Rows
cursor.execute("""
SELECT COUNT(*)
FROM travel_data;
""")

print("\nTotal Rows:")
print(cursor.fetchone()[0])

# Test 3 — Display First Five Rows
cursor.execute("""
SELECT *
FROM travel_data
LIMIT 5;
""")

rows = cursor.fetchall()
print("\nFirst Five Rows:")
for row in rows:
    print(row)

# Test 4 — View Table Schema
cursor.execute("""
PRAGMA table_info(travel_data);
""")

columns = cursor.fetchall()
print("\nTable Schema:\n")
for column in columns:
    print(column)

# Test 5 — Check Available Years
cursor.execute("""
SELECT InvoiceYear,
       COUNT(*)
FROM travel_data
GROUP BY InvoiceYear
ORDER BY InvoiceYear;
""")

print("\nRows by Year:")
for row in cursor.fetchall():
    print(row)

# Test 6 — Check Travel Categories
cursor.execute("""
SELECT SpendEventFlag,
       COUNT(*)
FROM travel_data
GROUP BY SpendEventFlag;
""")

print("\nSpend Categories:")
for row in cursor.fetchall():
    print(row)

conn.close()
print("\nDatabase verification completed successfully!")