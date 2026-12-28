
import pandas as pd
import sqlite3

# Load engineered dataset
df = pd.read_csv("data/processed/workforce_engineered.csv")

# Create SQLite database
connection = sqlite3.connect("data/workforce_analytics.db")

# Transfer dataset into SQLite
df.to_sql(
    "employees",
    connection,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

# Verify records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM employees")

print("Total employee records:", cursor.fetchone()[0])

connection.close()
