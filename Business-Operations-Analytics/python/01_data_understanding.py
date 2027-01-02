
import pandas as pd

# Path to the original Excel dataset
file_path = "Business-Operations-Analytics/data/raw/global_superstore_2016.xlsx"

# Load the workbook without loading every sheet's data immediately
workbook = pd.ExcelFile(file_path)

# Display all available sheets
print("\n--- WORKBOOK SHEETS ---")
print(workbook.sheet_names)

# Inspect each sheet individually
for sheet in workbook.sheet_names:

    print(f"\n{'=' * 60}")
    print(f"SHEET: {sheet}")
    print("=" * 60)

    # Load the current sheet into a DataFrame
    df = pd.read_excel(file_path, sheet_name=sheet)

    # Display dataset dimensions
    print("\n--- DIMENSIONS ---")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    # Display column names
    print("\n--- COLUMN NAMES ---")
    print(df.columns.tolist())

    # Display data types
    print("\n--- DATA TYPES ---")
    print(df.dtypes)

    # Check missing values
    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())

    # Check duplicate records
    print("\n--- DUPLICATE ROWS ---")
    print(df.duplicated().sum())

    # Display a sample of records
    print("\n--- FIRST FIVE RECORDS ---")
    print(df.head())
