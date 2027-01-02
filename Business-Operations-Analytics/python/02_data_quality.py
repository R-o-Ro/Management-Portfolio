
import pandas as pd

# Define the location of the original dataset
file_path = "Business-Operations-Analytics/data/raw/global_superstore_2016.xlsx"

# Load the three workbook sheets
orders = pd.read_excel(file_path, sheet_name="Orders")
returns = pd.read_excel(file_path, sheet_name="Returns")
people = pd.read_excel(file_path, sheet_name="People")

# --------------------------------------------------
# 1. CHECK UNIQUE VALUES AND DATE RANGE
# --------------------------------------------------

print("\n--- DATE RANGE ---")
print("First order:", orders["Order Date"].min())
print("Last order:", orders["Order Date"].max())

print("\n--- UNIQUE COUNTS ---")
print("Unique orders:", orders["Order ID"].nunique())
print("Unique customers:", orders["Customer ID"].nunique())
print("Unique products:", orders["Product ID"].nunique())
print("Unique countries:", orders["Country"].nunique())
print("Unique markets:", orders["Market"].nunique())

# --------------------------------------------------
# 2. CHECK NUMERICAL DATA
# --------------------------------------------------

print("\n--- NUMERICAL SUMMARY ---")
print(orders[["Sales", "Profit", "Quantity", "Discount", "Shipping Cost"]].describe())

# --------------------------------------------------
# 3. CHECK RETURN DATA
# --------------------------------------------------

# Identify how many unique orders were returned
returned_orders = returns["Order ID"].nunique()

# Check whether all return records match an order in the Orders sheet
matched_returns = returns["Order ID"].isin(orders["Order ID"]).sum()

print("\n--- RETURN VALIDATION ---")
print("Return records:", len(returns))
print("Unique returned orders:", returned_orders)
print("Return records matching Orders:", matched_returns)

# --------------------------------------------------
# 4. CHECK ORDER ID STRUCTURE
# --------------------------------------------------

# Check whether an order can contain multiple product rows
rows_per_order = orders.groupby("Order ID").size()

print("\n--- ORDER STRUCTURE ---")
print("Orders with multiple product rows:", (rows_per_order > 1).sum())
print("Maximum rows per order:", rows_per_order.max())

# --------------------------------------------------
# 5. CHECK MANAGER REGION MAPPING
# --------------------------------------------------

# Identify whether each region in Orders has a corresponding manager
order_regions = set(orders["Region"].unique())
manager_regions = set(people["Region"].unique())

print("\n--- REGIONAL MANAGER MAPPING ---")
print("Regions in Orders:", sorted(order_regions))
print("Regions in People:", sorted(manager_regions))
print("Regions without manager mapping:", sorted(order_regions - manager_regions))
print("Manager regions without orders:", sorted(manager_regions - order_regions))
