import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "Data_Chatbot.csv"
DB_FILE = BASE_DIR / "database" / "travel.db"

print("Loading CSV...")
df = pd.read_csv(CSV_FILE)
print(f"Loaded {len(df)} rows.")

date_columns = [
    "FirstEventDate",
    "InvoiceBookingDate",
    "InvoiceDate",
    "LastEventDate"
]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column],
        format="%d-%m-%Y",
        errors="coerce"
    )

conn = sqlite3.connect(DB_FILE)
print("Database connected.")

df.to_sql(
    "travel_data",
    conn,
    if_exists="replace",
    index=False
)

cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM travel_data")
row_count = cursor.fetchone()[0]
print(f"Rows in database: {row_count}")

conn.close()
print("Database created successfully!")