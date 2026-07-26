import sqlite3
from pathlib import Path
from sql_queries import TOTAL_SPEND

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "travel.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute(TOTAL_SPEND)
result = cursor.fetchone()

print("=" * 50)
print("KPI 1 - Total Spend (2025)")
print("=" * 50)
print(f"Total Spend: {result[0]}")

conn.close()