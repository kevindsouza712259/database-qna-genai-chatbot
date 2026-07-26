import sqlite3
from pathlib import Path

from src.sql_queries import HOTEL_SPEND

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "travel.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute(HOTEL_SPEND)

result = cursor.fetchone()

print("=" * 50)
print("KPI 2 - Hotel Spend (2025)")
print("=" * 50)
print(f"Hotel Spend: {result[0]}")

conn.close()