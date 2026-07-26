import sqlite3
from pathlib import Path


class DatabaseManager:
    """
    Handles connection to the SQLite database.
    """

    def __init__(self):
        base_dir = Path(__file__).resolve().parent.parent
        self.db_path = base_dir / "database" / "travel.db"

    def get_connection(self):
        """
        Return rows with column names.
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn