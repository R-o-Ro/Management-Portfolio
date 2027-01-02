
import pandas as pd

# Load the original Orders sheet
file_path = "Business-Operations-Analytics/data/raw/global_superstore_2016.xlsx"
orders = pd.read_excel(file_path, sheet_name="Orders")

# --------------------------------------------------
# 1. CHECK UNIQUE TRANSACTION IDENTIFIERS
# --------------------------------------------------

print("\n--- IDENTIFIER VALIDATION ---")

print("Unique Row IDs:", orders["Row ID"].nunique())
print("Total rows:", len(orders))
print("Duplicate Row IDs:", orders["Row ID"].duplicated().sum())

# --------------------------------------------------
# 2. CHECK DATE VALIDITY
# --------------------------------------------------

print("\n--- DATE VALIDATION ---")

# Calculate the number of days between ordering and shipping
orders["Delivery Days"] = (
    orders["Ship Date"] - orders["Order Date"]
).dt.days

print("Orders shipped before order date:",
      (orders["Delivery Days"] < 0).sum())

print("Orders shipped on order date:",
      (orders["Delivery Days"] == 0).sum())

print("Orders taking more than 30 days to ship:",
      (orders["Delivery Days"] > 30).sum())

print("\nDelivery time summary:")
print(orders["Delivery Days"].describe())

# --------------------------------------------------
# 3. CHECK NUMERICAL BUSINESS RULES
# --------------------------------------------------

print("\n--- NUMERICAL VALIDATION ---")

print("Sales less than or equal to zero:",
      (orders["Sales"] <= 0).sum())

print("Quantity less than or equal to zero:",
      (orders["Quantity"] <= 0).sum())

print("Discount below zero:",
      (orders["Discount"] < 0).sum())

print("Discount above 100%:",
      (orders["Discount"] > 1).sum())

print("Negative shipping costs:",
      (orders["Shipping Cost"] < 0).sum())

# Negative profit is valid for this analysis, so we only count it
print("Loss-making transaction rows:",
      (orders["Profit"] < 0).sum())

# --------------------------------------------------
# 4. CHECK CATEGORICAL VALUES
# --------------------------------------------------

print("\n--- CATEGORICAL VALUES ---")

categorical_columns = [
    "Ship Mode",
    "Segment",
    "Category",
    "Sub-Category",
    "Market",
    "Order Priority"
]

for column in categorical_columns:
    print(f"\n{column}:")
    print(orders[column].value_counts())

# --------------------------------------------------
# 5. CHECK SALES AND PROFIT EXTREMES
# --------------------------------------------------

print("\n--- HIGHEST SALES TRANSACTIONS ---")
print(
    orders.nlargest(5, "Sales")[
        ["Order ID", "Product Name", "Sales", "Profit", "Discount"]
    ]
)

print("\n--- LARGEST LOSS-MAKING TRANSACTIONS ---")
print(
    orders.nsmallest(5, "Profit")[
        ["Order ID", "Product Name", "Sales", "Profit", "Discount"]
    ]
)
