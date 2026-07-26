from src.database_manager import DatabaseManager

db = DatabaseManager()

conn = db.get_connection()

print("=" * 50)
print("Database Connected Successfully!")
print("=" * 50)

conn.close()

print("Connection Closed.")