
import pandas as pd
import sqlite3
from pathlib import Path

# --------------------------------------------------
# 1. DEFINE FILE PATHS
# --------------------------------------------------

data_folder = Path("Business-Operations-Analytics/data")

processed_folder = data_folder / "processed"
database_path = data_folder / "business_operations.db"

# --------------------------------------------------
# 2. LOAD CLEANED DATA
# --------------------------------------------------

orders = pd.read_csv(
    processed_folder / "orders_clean.csv",
    parse_dates=["order_date", "ship_date"]
)

returns = pd.read_csv(
    processed_folder / "returns_clean.csv"
)

people = pd.read_csv(
    processed_folder / "people_clean.csv"
)

# --------------------------------------------------
# 3. CREATE SQLITE DATABASE
# --------------------------------------------------

# Connect to the database. SQLite creates it if it doesn't exist.
connection = sqlite3.connect(database_path)

# --------------------------------------------------
# 4. LOAD DATA INTO DATABASE TABLES
# --------------------------------------------------

# Store transaction-level data
orders.to_sql(
    "orders",
    connection,
    if_exists="replace",
    index=False
)

# Store returned-order records
returns.to_sql(
    "returns",
    connection,
    if_exists="replace",
    index=False
)

# Store regional manager information
people.to_sql(
    "people",
    connection,
    if_exists="replace",
    index=False
)

# --------------------------------------------------
# 5. CREATE INDEXES FOR FASTER QUERIES
# --------------------------------------------------

# Index frequently used join and filtering columns
connection.execute(
    "CREATE INDEX idx_orders_order_id ON orders(order_id)"
)

connection.execute(
    "CREATE INDEX idx_orders_customer_id ON orders(customer_id)"
)

connection.execute(
    "CREATE INDEX idx_orders_product_id ON orders(product_id)"
)

connection.execute(
    "CREATE INDEX idx_orders_region ON orders(region)"
)

connection.execute(
    "CREATE INDEX idx_orders_order_date ON orders(order_date)"
)

# --------------------------------------------------
# 6. VERIFY DATABASE TABLES
# --------------------------------------------------

print("\n--- DATABASE TABLES ---")

tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table'",
    connection
)

print(tables)

# Display row counts for each table
print("\n--- TABLE ROW COUNTS ---")

for table in ["orders", "returns", "people"]:

    count = pd.read_sql_query(
        f"SELECT COUNT(*) AS total FROM {table}",
        connection
    )

    print(f"{table}: {count.iloc[0]['total']}")

# --------------------------------------------------
# 7. CLOSE DATABASE CONNECTION
# --------------------------------------------------

connection.close()

print("\nDatabase created successfully!")
print("Location:", database_path)
