import sqlite3
from pathlib import Path

from src.sql_queries import SAVINGS_PERCENTAGE

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "travel.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute(SAVINGS_PERCENTAGE)

result = cursor.fetchone()

print("=" * 60)
print("KPI 7 - Savings Percentage (2025)")
print("=" * 60)
print(f"Savings Percentage: {result[0]} %")

conn.close()