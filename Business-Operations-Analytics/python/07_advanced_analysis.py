
"""
PROJECT 2: BUSINESS OPERATIONS & STRATEGIC PERFORMANCE ANALYSIS
Advanced Python Analysis

Analyses:
1. Customer RFM segmentation
2. Product profitability
3. Market profitability
4. Monthly and quarterly seasonality
5. Discount-profitability relationship
6. Exportable tables and visualisations

Input:
    data/processed/orders_clean.csv
    data/processed/returns_clean.csv

Outputs:
    reports/tables/
    reports/figures/

Note:
The dataset is fictional. Monetary values are kept in their
original dataset units. Observed relationships are not proof
of causation.
"""

from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


warnings.filterwarnings("ignore", category=FutureWarning)

# ============================================================
# 1. PROJECT PATHS AND SETTINGS
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

ORDERS_PATH = PROJECT_DIR / "data" / "processed" / "orders_clean.csv"
RETURNS_PATH = PROJECT_DIR / "data" / "processed" / "returns_clean.csv"

TABLES_DIR = PROJECT_DIR / "reports" / "tables"
FIGURES_DIR = PROJECT_DIR / "reports" / "figures"

TABLES_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def normalise_columns(df):
    """Convert column names into lowercase snake_case."""
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )
    return df


def find_column(df, possible_names, required=True):
    """
    Find a column using a list of possible names.
    This makes the script more tolerant of different
    column naming conventions.
    """
    for name in possible_names:
        if name in df.columns:
            return name

    if required:
        raise ValueError(
            f"Could not find any of these columns: {possible_names}\n"
            f"Available columns: {list(df.columns)}"
        )

    return None


def save_table(df, filename):
    """Save an analysis table as CSV."""
    output_path = TABLES_DIR / filename
    df.to_csv(output_path, index=False)
    print(f"Saved table: {output_path.name}")


def save_chart(filename):
    """Save the current Matplotlib chart."""
    output_path = FIGURES_DIR / filename
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Saved chart: {output_path.name}")


def calculate_margin(profit, revenue):
    """Calculate weighted profit margin safely."""
    return np.where(
        revenue != 0,
        (profit / revenue) * 100,
        np.nan
    )


def print_section(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ============================================================
# 3. LOAD AND PREPARE DATA
# ============================================================

print_section("LOADING DATA")

if not ORDERS_PATH.exists():
    raise FileNotFoundError(
        f"Orders file not found: {ORDERS_PATH}"
    )

orders = pd.read_csv(ORDERS_PATH)
orders = normalise_columns(orders)

print(f"Orders loaded: {orders.shape[0]:,} rows")
print(f"Columns: {list(orders.columns)}")

# Identify important columns.
customer_col = find_column(
    orders, ["customer_id"]
)

order_col = find_column(
    orders, ["order_id"]
)

date_col = find_column(
    orders, ["order_date"]
)

sales_col = find_column(
    orders, ["sales", "revenue"]
)

profit_col = find_column(
    orders, ["profit"]
)

discount_col = find_column(
    orders, ["discount"]
)

category_col = find_column(
    orders, ["category"]
)

subcategory_col = find_column(
    orders, ["sub_category", "subcategory"],
    required=False
)

product_col = find_column(
    orders, ["product_name"],
    required=False
)

market_col = find_column(
    orders, ["market"],
    required=False
)

region_col = find_column(
    orders, ["region"],
    required=False
)

quantity_col = find_column(
    orders, ["quantity"],
    required=False
)

# Convert important fields to numeric.
for col in [sales_col, profit_col, discount_col]:
    orders[col] = pd.to_numeric(
        orders[col], errors="coerce"
    )

if quantity_col:
    orders[quantity_col] = pd.to_numeric(
        orders[quantity_col], errors="coerce"
    )

# Convert order date.
orders[date_col] = pd.to_datetime(
    orders[date_col], errors="coerce"
)

# Remove rows that cannot support the core analysis.
orders = orders.dropna(
    subset=[
        customer_col,
        order_col,
        date_col,
        sales_col,
        profit_col
    ]
).copy()

# Remove rows with missing discount values from discount analysis
# only. The main dataset remains intact.
orders["analysis_year"] = orders[date_col].dt.year
orders["analysis_month"] = orders[date_col].dt.month
orders["analysis_quarter"] = orders[date_col].dt.quarter

orders["profit_margin"] = calculate_margin(
    orders[profit_col],
    orders[sales_col]
)

print(f"Usable transaction rows: {len(orders):,}")
print(
    f"Date range: {orders[date_col].min().date()} "
    f"to {orders[date_col].max().date()}"
)


# ============================================================
# 4. CUSTOMER RFM ANALYSIS
# ============================================================

print_section("ANALYSIS 1: CUSTOMER RFM SEGMENTATION")

# RFM means:
# Recency: How recently did the customer purchase?
# Frequency: How many distinct orders did the customer place?
# Monetary: How much revenue did the customer generate?

# First aggregate transaction rows to order level.
# This avoids counting multiple product rows as separate orders.
customer_orders = (
    orders.groupby(
        [customer_col, order_col],
        as_index=False
    )
    .agg(
        order_date=(date_col, "max"),
        order_revenue=(sales_col, "sum"),
        order_profit=(profit_col, "sum")
    )
)

analysis_date = (
    customer_orders["order_date"].max()
    + pd.Timedelta(days=1)
)

# Calculate customer-level RFM metrics.
rfm = (
    customer_orders.groupby(customer_col)
    .agg(
        last_purchase=("order_date", "max"),
        frequency=(order_col, "nunique"),
        monetary=("order_revenue", "sum"),
        total_profit=("order_profit", "sum")
    )
    .reset_index()
)

rfm["recency"] = (
    analysis_date - rfm["last_purchase"]
).dt.days

rfm["customer_profit_margin"] = calculate_margin(
    rfm["total_profit"],
    rfm["monetary"]
)

# Rank-based quintiles provide scores from 1 to 5.
# Lower recency is better, while higher frequency and
# monetary value are better.
# Use average ranking so customers with identical values
# receive identical RFM scores instead of arbitrary rankings.

def create_quintile_score(series, reverse=False):
    percentile_rank = series.rank(
        method="average",
        pct=True,
        ascending=True
    )

    score = np.ceil(percentile_rank * 5).clip(1, 5)

    if reverse:
        score = 6 - score

    return score.astype(int)


rfm["R_score"] = create_quintile_score(
    rfm["recency"],
    reverse=True
)

rfm["F_score"] = create_quintile_score(
    rfm["frequency"]
)

rfm["M_score"] = create_quintile_score(
    rfm["monetary"]
)
# Inspect the distribution of RFM scores before finalising segments.

print("\n--- RFM SCORE DISTRIBUTION ---")

for score_column in ["R_score", "F_score", "M_score"]:
    print(f"\n{score_column} distribution:")
    print(
        rfm[score_column]
        .value_counts()
        .sort_index()
        .to_string()
    )

print("\n--- RFM SCORE COMBINATIONS ---")

print(
    rfm.groupby(
        ["R_score", "F_score"]
    ).size().unstack(fill_value=0)
)
rfm["RFM_score"] = (
    rfm["R_score"]
    + rfm["F_score"]
    + rfm["M_score"]
)

# Assign customer segments using all three RFM dimensions.
# Recency identifies customer activity, while frequency
# and monetary scores distinguish customer value.

def assign_segment(row):
    r = row["R_score"]
    f = row["F_score"]
    m = row["M_score"]

    # Recent, frequent and high-value customers
    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"

    # Recently active customers with strong purchase history
    elif r >= 3 and f >= 4:
        return "Loyal Customers"

    # Recent customers with moderate purchase frequency
    elif r >= 4 and f <= 2 and m >= 3:
        return "Potential Loyalists"

    # Recent customers with low frequency and low monetary value
    elif r >= 4 and f <= 2:
        return "New Customers"

    # Previously valuable customers who have become inactive
    elif r <= 2 and (f >= 4 or m >= 4):
        return "At Risk"

    # Inactive customers with low purchase frequency and value
    elif r <= 2 and f <= 2 and m <= 3:
        return "Hibernating"

    # Remaining customers with mixed RFM characteristics
    else:
        return "Others"


rfm["customer_segment"] = rfm.apply(
    assign_segment,
    axis=1
)
# Validate final RFM segmentation

print("\n--- RFM SEGMENT VALIDATION ---")

print("Total customers:", len(rfm))

print("Unassigned customers:",
      rfm["customer_segment"].isna().sum())

print("\nCustomer count by segment:")
print(rfm["customer_segment"].value_counts())

print("\nUnique customer check:",
      rfm[customer_col].nunique())
# Segment summary.
segment_summary = (
    rfm.groupby("customer_segment")
    .agg(
        customers=(customer_col, "nunique"),
        revenue=("monetary", "sum"),
        profit=("total_profit", "sum"),
        average_revenue=("monetary", "mean"),
        average_frequency=("frequency", "mean"),
        average_recency=("recency", "mean")
    )
    .reset_index()
)

segment_summary["profit_margin"] = calculate_margin(
    segment_summary["profit"],
    segment_summary["revenue"]
)

segment_summary["revenue_contribution_percent"] = (
    segment_summary["revenue"]
    / segment_summary["revenue"].sum()
    * 100
)

segment_summary = segment_summary.sort_values(
    "revenue", ascending=False
)

save_table(
    segment_summary,
    "customer_segment_summary.csv"
)

print("\n--- CUSTOMER SEGMENT SUMMARY ---")
print(
    segment_summary.round(2).to_string(index=False)
)

# Chart: customer count by segment.
plt.figure(figsize=(11, 6))

segment_counts = (
    rfm["customer_segment"]
    .value_counts()
    .sort_values(ascending=False)
)

plt.bar(
    segment_counts.index,
    segment_counts.values
)

plt.title("Customer Distribution by RFM Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30, ha="right")

save_chart("01_customer_segment_distribution.png")


# ============================================================
# 5. PRODUCT PROFITABILITY ANALYSIS
# ============================================================

print_section("ANALYSIS 2: PRODUCT PROFITABILITY")

product_group_cols = [category_col]

if subcategory_col:
    product_group_cols.append(subcategory_col)

if product_col:
    product_group_cols.append(product_col)

product_summary = (
    orders.groupby(product_group_cols)
    .agg(
        transaction_rows=(order_col, "size"),
        unique_orders=(order_col, "nunique"),
        revenue=(sales_col, "sum"),
        profit=(profit_col, "sum"),
        average_discount=(discount_col, "mean")
    )
    .reset_index()
)

if quantity_col:
    quantity_summary = (
        orders.groupby(product_group_cols)[quantity_col]
        .sum()
        .reset_index(name="units_sold")
    )

    product_summary = product_summary.merge(
        quantity_summary,
        on=product_group_cols,
        how="left"
    )

product_summary["profit_margin"] = calculate_margin(
    product_summary["profit"],
    product_summary["revenue"]
)

product_summary["loss_making"] = (
    product_summary["profit"] < 0
)

product_summary = product_summary.sort_values(
    "profit", ascending=True
)

save_table(
    product_summary,
    "product_profitability.csv"
)

print("\n--- 15 LOWEST-PROFIT PRODUCTS / SUBCATEGORIES ---")
print(
    product_summary.head(15).round(2).to_string(index=False)
)

# Subcategory-level chart, if available.
if subcategory_col:
    subcategory_summary = (
        orders.groupby(subcategory_col)
        .agg(
            revenue=(sales_col, "sum"),
            profit=(profit_col, "sum")
        )
        .reset_index()
    )

    subcategory_summary["profit_margin"] = calculate_margin(
        subcategory_summary["profit"],
        subcategory_summary["revenue"]
    )

    subcategory_summary = subcategory_summary.sort_values(
        "profit"
    )

    plt.figure(figsize=(12, 7))

    plt.barh(
        subcategory_summary[subcategory_col],
        subcategory_summary["profit"]
    )

    plt.axvline(0, linewidth=1)
    plt.title("Profit by Product Subcategory")
    plt.xlabel("Profit (dataset units)")
    plt.ylabel("Subcategory")

    save_chart("02_subcategory_profitability.png")


# ============================================================
# 6. MARKET PROFITABILITY ANALYSIS
# ============================================================

print_section("ANALYSIS 3: MARKET PROFITABILITY")

if market_col:
    market_summary = (
        orders.groupby(market_col)
        .agg(
            transaction_rows=(order_col, "size"),
            unique_orders=(order_col, "nunique"),
            revenue=(sales_col, "sum"),
            profit=(profit_col, "sum"),
            average_discount=(discount_col, "mean")
        )
        .reset_index()
    )

    market_summary["profit_margin"] = calculate_margin(
        market_summary["profit"],
        market_summary["revenue"]
    )

    market_summary["revenue_contribution_percent"] = (
        market_summary["revenue"]
        / market_summary["revenue"].sum()
        * 100
    )

    market_summary = market_summary.sort_values(
        "profit", ascending=False
    )

    save_table(
        market_summary,
        "market_profitability.csv"
    )

    print("\n--- MARKET PROFITABILITY ---")
    print(
        market_summary.round(2).to_string(index=False)
    )

    # Revenue vs profit by market.
    plt.figure(figsize=(10, 6))

    x = np.arange(len(market_summary))
    width = 0.38

    plt.bar(
        x - width / 2,
        market_summary["revenue"],
        width,
        label="Revenue"
    )

    plt.bar(
        x + width / 2,
        market_summary["profit"],
        width,
        label="Profit"
    )

    plt.xticks(
        x,
        market_summary[market_col],
        rotation=25,
        ha="right"
    )

    plt.title("Revenue and Profit by Market")
    plt.ylabel("Dataset monetary units")
    plt.legend()

    save_chart("03_market_revenue_profit.png")

else:
    print("Market column not available. Skipping market analysis.")


# ============================================================
# 7. SEASONALITY ANALYSIS
# ============================================================

print_section("ANALYSIS 4: SEASONALITY")

# Monthly performance across the full dataset.
monthly_summary = (
    orders.groupby("analysis_month")
    .agg(
        revenue=(sales_col, "sum"),
        profit=(profit_col, "sum"),
        transaction_rows=(order_col, "size"),
        unique_orders=(order_col, "nunique")
    )
    .reset_index()
)

monthly_summary["profit_margin"] = calculate_margin(
    monthly_summary["profit"],
    monthly_summary["revenue"]
)

save_table(
    monthly_summary,
    "monthly_seasonality.csv"
)

print("\n--- MONTHLY PERFORMANCE ---")
print(
    monthly_summary.round(2).to_string(index=False)
)

month_names = {
    1: "Jan", 2: "Feb", 3: "Mar",
    4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep",
    10: "Oct", 11: "Nov", 12: "Dec"
}

monthly_summary["month_name"] = (
    monthly_summary["analysis_month"].map(month_names)
)

plt.figure(figsize=(11, 6))

plt.plot(
    monthly_summary["month_name"],
    monthly_summary["revenue"],
    marker="o"
)

plt.title("Monthly Revenue Pattern")
plt.xlabel("Month")
plt.ylabel("Revenue (dataset units)")
plt.grid(True, alpha=0.3)

save_chart("04_monthly_revenue_seasonality.png")


# Year-quarter analysis.
quarterly_summary = (
    orders.groupby(
        ["analysis_year", "analysis_quarter"]
    )
    .agg(
        revenue=(sales_col, "sum"),
        profit=(profit_col, "sum"),
        unique_orders=(order_col, "nunique")
    )
    .reset_index()
    .sort_values(
        ["analysis_year", "analysis_quarter"]
    )
)

quarterly_summary["quarter_index"] = (
    quarterly_summary["analysis_year"] * 4
    + quarterly_summary["analysis_quarter"]
)

quarterly_summary["previous_quarter_revenue"] = (
    quarterly_summary["revenue"].shift(1)
)

quarterly_summary["revenue_change"] = (
    quarterly_summary["revenue"]
    - quarterly_summary["previous_quarter_revenue"]
)

quarterly_summary["revenue_growth_percent"] = (
    quarterly_summary["revenue_change"]
    / quarterly_summary["previous_quarter_revenue"]
    * 100
)

quarterly_summary["profit_margin"] = calculate_margin(
    quarterly_summary["profit"],
    quarterly_summary["revenue"]
)

save_table(
    quarterly_summary,
    "quarterly_seasonality.csv"
)

print("\n--- QUARTERLY PERFORMANCE ---")
print(
    quarterly_summary.round(2).to_string(index=False)
)

# Compare the same quarter across different years.
quarter_comparison = (
    quarterly_summary.pivot(
        index="analysis_quarter",
        columns="analysis_year",
        values="revenue"
    )
)

save_table(
    quarter_comparison.reset_index(),
    "same_quarter_year_comparison.csv"
)

plt.figure(figsize=(11, 6))

for year, group in quarterly_summary.groupby("analysis_year"):
    plt.plot(
        group["analysis_quarter"],
        group["revenue"],
        marker="o",
        label=str(year)
    )

plt.title("Quarterly Revenue by Year")
plt.xlabel("Quarter")
plt.ylabel("Revenue (dataset units)")
plt.xticks([1, 2, 3, 4], ["Q1", "Q2", "Q3", "Q4"])
plt.legend(title="Year")
plt.grid(True, alpha=0.3)

save_chart("05_quarterly_revenue_by_year.png")


# ============================================================
# 8. DISCOUNT-PROFITABILITY ANALYSIS
# ============================================================

print_section("ANALYSIS 5: DISCOUNT AND PROFITABILITY")

discount_data = orders.dropna(
    subset=[discount_col, sales_col, profit_col]
).copy()

# Use the same discount bands as the SQL analysis.
conditions = [
    discount_data[discount_col] == 0,
    (discount_data[discount_col] > 0)
    & (discount_data[discount_col] <= 0.10),
    (discount_data[discount_col] > 0.10)
    & (discount_data[discount_col] <= 0.20),
    (discount_data[discount_col] > 0.20)
    & (discount_data[discount_col] <= 0.30),
    (discount_data[discount_col] > 0.30)
    & (discount_data[discount_col] <= 0.50),
    discount_data[discount_col] > 0.50
]

labels = [
    "0% - No Discount",
    "1-10%",
    "11-20%",
    "21-30%",
    "31-50%",
    "Above 50%"
]

discount_data["discount_band"] = np.select(
    conditions,
    labels,
    default="Other"
)

discount_summary = (
    discount_data.groupby("discount_band", observed=False)
    .agg(
        transaction_rows=(order_col, "size"),
        unique_orders=(order_col, "nunique"),
        revenue=(sales_col, "sum"),
        profit=(profit_col, "sum"),
        average_discount=(discount_col, "mean")
    )
    .reset_index()
)

discount_summary["profit_margin"] = calculate_margin(
    discount_summary["profit"],
    discount_summary["revenue"]
)

discount_summary["loss_making_rows"] = (
    discount_data.assign(
        loss_making=discount_data[profit_col] < 0
    )
    .groupby("discount_band")["loss_making"]
    .sum()
    .reindex(discount_summary["discount_band"])
    .values
)

discount_summary["loss_making_percent"] = (
    discount_summary["loss_making_rows"]
    / discount_summary["transaction_rows"]
    * 100
)

save_table(
    discount_summary,
    "discount_profitability_python.csv"
)

print("\n--- DISCOUNT BAND PROFITABILITY ---")
print(
    discount_summary.round(2).to_string(index=False)
)

# Spearman rank correlation.
# This measures the strength and direction of a monotonic
# association. It does not establish a causal relationship.
spearman_discount_profit = discount_data[
    [discount_col, profit_col]
].corr(method="spearman").iloc[0, 1]

spearman_discount_margin = discount_data[
    [discount_col, "profit_margin"]
].corr(method="spearman").iloc[0, 1]

correlation_summary = pd.DataFrame({
    "relationship": [
        "Discount vs Profit",
        "Discount vs Profit Margin"
    ],
    "spearman_correlation": [
        spearman_discount_profit,
        spearman_discount_margin
    ]
})

save_table(
    correlation_summary,
    "discount_correlation_analysis.csv"
)

print("\n--- SPEARMAN CORRELATION ---")
print(correlation_summary.round(4).to_string(index=False))

# Discount vs profit margin chart.
plt.figure(figsize=(10, 6))

plt.bar(
    discount_summary["discount_band"],
    discount_summary["profit_margin"]
)

plt.axhline(0, linewidth=1)
plt.title("Profit Margin Across Discount Bands")
plt.xlabel("Discount Band")
plt.ylabel("Profit Margin (%)")
plt.xticks(rotation=25, ha="right")

save_chart("06_discount_profitability.png")

# Scatter plot: sample transactions for readability.
scatter_data = discount_data.sample(
    n=min(5000, len(discount_data)),
    random_state=42
)

plt.figure(figsize=(10, 6))

plt.scatter(
    scatter_data[discount_col],
    scatter_data[profit_col],
    alpha=0.35
)

plt.title("Discount vs Transaction Profit")
plt.xlabel("Discount")
plt.ylabel("Transaction Profit (dataset units)")
plt.grid(True, alpha=0.2)

save_chart("07_discount_vs_profit_scatter.png")


# ============================================================
# 9. RETURN ANALYSIS BY CUSTOMER SEGMENT
# ============================================================

print_section("ANALYSIS 6: RETURNS AND CUSTOMER SEGMENTS")

if RETURNS_PATH.exists():
    returns = pd.read_csv(RETURNS_PATH)
    returns = normalise_columns(returns)

    returns_order_col = find_column(
        returns, ["order_id"]
    )

    # Use unique returned order IDs. A returned order can
    # contain multiple product rows in the Orders dataset.
    returned_order_ids = set(
        returns[returns_order_col].dropna().unique()
    )

    customer_order_return = customer_orders.copy()

    customer_order_return["is_returned"] = (
        customer_order_return[order_col]
        .isin(returned_order_ids)
        .astype(int)
    )

    customer_returns = (
        customer_order_return.groupby(customer_col)
        .agg(
            total_orders=(order_col, "nunique"),
            returned_orders=("is_returned", "sum")
        )
        .reset_index()
    )

    customer_returns["customer_return_rate"] = (
        customer_returns["returned_orders"]
        / customer_returns["total_orders"]
        * 100
    )

    customer_returns = customer_returns.merge(
        rfm[[customer_col, "customer_segment"]],
        on=customer_col,
        how="left"
    )

    return_segment_summary = (
        customer_returns.groupby("customer_segment")
        .agg(
            customers=(customer_col, "nunique"),
            total_orders=("total_orders", "sum"),
            returned_orders=("returned_orders", "sum")
        )
        .reset_index()
    )

    return_segment_summary["return_rate"] = (
        return_segment_summary["returned_orders"]
        / return_segment_summary["total_orders"]
        * 100
    )

    save_table(
        return_segment_summary,
        "returns_by_customer_segment.csv"
    )

    print("\n--- RETURNS BY CUSTOMER SEGMENT ---")
    print(
        return_segment_summary.round(2).to_string(index=False)
    )

else:
    print("Returns file not found. Skipping customer return analysis.")


# ============================================================
# 10. FINAL SUMMARY
# ============================================================

print_section("ADVANCED ANALYSIS COMPLETED")

print(f"Transaction rows analysed: {len(orders):,}")
print(f"Unique customers: {orders[customer_col].nunique():,}")
print(f"Unique orders: {orders[order_col].nunique():,}")

print(
    f"Total revenue: {orders[sales_col].sum():,.2f}"
)

print(
    f"Total profit: {orders[profit_col].sum():,.2f}"
)

overall_margin = (
    orders[profit_col].sum()
    / orders[sales_col].sum()
    * 100
)

print(f"Overall profit margin: {overall_margin:.2f}%")

print("\nOutput folders:")
print(f"Tables: {TABLES_DIR}")
print(f"Charts: {FIGURES_DIR}")

print("\nAll advanced Python analyses completed successfully.")
