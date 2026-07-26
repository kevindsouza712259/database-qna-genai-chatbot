from src.sql_executor import SQLExecutor
from src.sql_queries import TOTAL_SPEND

executor = SQLExecutor()

results = executor.execute_query(TOTAL_SPEND)

print("=" * 60)
print("Testing SQL Executor")
print("=" * 60)

print(results)