from src.database_manager import DatabaseManager


class SQLExecutor:
    """
    Executes SQL queries against the SQLite database.
    """

    def __init__(self):
        self.db = DatabaseManager()

    def execute_query(self, query, params=None):
        """
        Executes a SQL query and returns all rows.

        Args:
            query (str): SQL query
            params (tuple): Optional parameters

        Returns:
            list: Query results
        """
        conn = self.db.get_connection()

        try:
            cursor = conn.cursor()

            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            results = cursor.fetchall()

            return [dict(row) for row in results]

        finally:
            conn.close()