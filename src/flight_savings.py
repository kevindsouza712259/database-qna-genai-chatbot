import sqlite3
from pathlib import Path

from src.sql_queries import FLIGHT_SAVINGS_OPPORTUNITY

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "travel.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute(FLIGHT_SAVINGS_OPPORTUNITY)

result = cursor.fetchone()

print("=" * 60)
print("KPI 4 - Flight Savings Opportunity (2025)")
print("=" * 60)
print(f"Flight Savings Opportunity: {result[0]}")

conn.close()