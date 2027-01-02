
import sqlite3
import pandas as pd
from pathlib import Path

# Connect to the business operations database
database_path = "Business-Operations-Analytics/data/business_operations.db"
#sql_path = Path("Business-Operations-Analytics/sql/01_financial_performance.sql")
#sql_path = Path("Business-Operations-Analytics/sql/02_discount_profitability.sql")
#sql_path = Path("Business-Operations-Analytics/sql/03_customer_analysis.sql")
#sql_path = Path("Business-Operations-Analytics/sql/04_operational_efficiency.sql")


sql_path = Path("Business-Operations-Analytics/sql/05_strategic_analysis.sql")
connection = sqlite3.connect(database_path)

# Read all SQL queries from the file
sql_content = sql_path.read_text(encoding="utf-8")

# Remove SQL comments before splitting queries
cleaned_lines = [
    line for line in sql_content.splitlines()
    if not line.strip().startswith("--")
]

cleaned_sql = "\n".join(cleaned_lines)

# Split the file into individual SQL statements
queries = [
    query.strip()
    for query in cleaned_sql.split(";")
    if query.strip()
]

# Execute and display each query
for index, query in enumerate(queries, start=1):

    print("\n" + "=" * 65)
    print(f"FINANCIAL ANALYSIS {index}")
    print("=" * 65)

    result = pd.read_sql_query(query, connection)

    # Display the results without truncating columns
    print(result.to_string(index=False))

connection.close()

print("\nAll financial analysis queries executed successfully.")
