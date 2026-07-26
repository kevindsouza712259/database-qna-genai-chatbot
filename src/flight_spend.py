import sqlite3
from pathlib import Path

from src.sql_queries import FLIGHT_SPEND

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "travel.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute(FLIGHT_SPEND)

result = cursor.fetchone()

print("=" * 50)
print("KPI 3 - Flight Spend (2025)")
print("=" * 50)
print(f"Flight Spend: {result[0]}")

conn.close()