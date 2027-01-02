
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. DEFINE FILE PATHS
# --------------------------------------------------

# Locate the original workbook
file_path = "Business-Operations-Analytics/data/raw/global_superstore_2016.xlsx"

# Create the processed data folder if it doesn't exist
output_folder = Path("Business-Operations-Analytics/data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. LOAD THE THREE WORKBOOK SHEETS
# --------------------------------------------------

orders = pd.read_excel(file_path, sheet_name="Orders")
returns = pd.read_excel(file_path, sheet_name="Returns")
people = pd.read_excel(file_path, sheet_name="People")

# --------------------------------------------------
# 3. STANDARDISE COLUMN NAMES
# --------------------------------------------------

# Convert column names to lowercase snake_case
def clean_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )
    return df

orders = clean_column_names(orders)
returns = clean_column_names(returns)
people = clean_column_names(people)

# --------------------------------------------------
# 4. CLEAN AND PREPARE ORDERS DATA
# --------------------------------------------------

# Remove unnecessary whitespace from text columns
for column in orders.select_dtypes(include="object").columns:
    orders[column] = orders[column].str.strip()

# Ensure date columns use datetime format
orders["order_date"] = pd.to_datetime(orders["order_date"])
orders["ship_date"] = pd.to_datetime(orders["ship_date"])

# Ensure numerical business columns have numeric types
numeric_columns = [
    "sales",
    "profit",
    "quantity",
    "discount",
    "shipping_cost"
]

for column in numeric_columns:
    orders[column] = pd.to_numeric(orders[column], errors="coerce")

# --------------------------------------------------
# 5. CREATE NEW BUSINESS METRICS
# --------------------------------------------------

# Calculate the number of days between ordering and shipping
orders["delivery_days"] = (
    orders["ship_date"] - orders["order_date"]
).dt.days

# Calculate profit margin as a percentage of sales
orders["profit_margin"] = (
    orders["profit"] / orders["sales"]
) * 100

# Extract time-based features for trend analysis
orders["order_year"] = orders["order_date"].dt.year
orders["order_month"] = orders["order_date"].dt.month
orders["order_quarter"] = orders["order_date"].dt.quarter

# --------------------------------------------------
# 6. PREPARE RETURNS DATA
# --------------------------------------------------

# Keep only the fields needed for return analysis
returns = returns[["order_id", "returned", "region"]].copy()

# Create a simple return indicator
returns["is_returned"] = returns["returned"].str.lower().eq("yes")

# --------------------------------------------------
# 7. ADD RETURN INFORMATION TO ORDERS
# --------------------------------------------------

# Join returns using Order ID.
# Many transaction rows can belong to one returned order.
orders = orders.merge(
    returns[["order_id", "is_returned"]],
    on="order_id",
    how="left",
    validate="many_to_one"
)

# Orders without a matching return record are treated as not returned
orders["is_returned"] = orders["is_returned"].fillna(False).astype(bool)

# --------------------------------------------------
# 8. ADD REGIONAL MANAGER INFORMATION
# --------------------------------------------------

# Prepare the regional manager mapping
people = people.rename(columns={"person": "regional_manager"})

# Join on exact region names.
# Canada remains unmapped because there is no matching Canada entry.
orders = orders.merge(
    people[["region", "regional_manager"]],
    on="region",
    how="left",
    validate="many_to_one"
)

# --------------------------------------------------
# 9. EXPORT CLEANED DATA
# --------------------------------------------------

# Save the cleaned transaction-level dataset
orders.to_csv(output_folder / "orders_clean.csv", index=False)

# Save the supporting tables separately
returns.to_csv(output_folder / "returns_clean.csv", index=False)
people.to_csv(output_folder / "people_clean.csv", index=False)

# --------------------------------------------------
# 10. DISPLAY CLEANING SUMMARY
# --------------------------------------------------

print("\n--- CLEANING COMPLETED ---")

print("Orders shape:", orders.shape)
print("Returns shape:", returns.shape)
print("People shape:", people.shape)

print("\n--- NEW COLUMNS ---")
print([
    "delivery_days",
    "profit_margin",
    "order_year",
    "order_month",
    "order_quarter",
    "is_returned",
    "regional_manager"
])

print("\n--- RETURN SUMMARY ---")
print(orders["is_returned"].value_counts())

print("\n--- MANAGER MAPPING ---")
print("Mapped transaction rows:", orders["regional_manager"].notna().sum())
print("Unmapped transaction rows:", orders["regional_manager"].isna().sum())

print("\n--- MISSING VALUES AFTER CLEANING ---")
print(orders.isnull().sum())

print("\n--- PROCESSED FILES CREATED ---")
print("orders_clean.csv")
print("returns_clean.csv")
print("people_clean.csv")
