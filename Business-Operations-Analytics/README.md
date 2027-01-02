# Business Operations & Strategic Performance Analysis

An end-to-end business analytics project analysing retail sales, profitability, customer behaviour, discount effectiveness, and operational performance using Python, SQL, and Power BI.

## Project Overview

This project examines a multi-market retail dataset to identify business performance patterns, evaluate profitability, understand customer segments, and develop data-driven strategic recommendations.

The analysis combines data preparation, exploratory analysis, SQL-based business queries, advanced Python analytics, and an interactive Power BI dashboard.

**Key objectives:**
- Evaluate overall revenue, profit, and profitability across markets and product categories.
- Identify the relationship between discount levels and profitability.
- Analyse customer purchasing behaviour through RFM segmentation.
- Examine seasonal sales patterns and shipping performance.
- Identify business improvement opportunities and translate findings into actionable recommendations.

## Technology Stack

| Area | Tools |
|---|---|
| Data analysis | Python, Pandas, NumPy |
| Database | SQLite |
| Querying | SQL |
| Visualisation | Matplotlib, Seaborn, Power BI |
| Data preparation | Python, Excel source dataset |
| Development | VS Code, Jupyter/Python environment |

## Dataset

**Dataset:** Global Superstore 2016

The dataset contains retail transaction records across multiple markets, regions, product categories, customer segments, and shipping modes.

| Dataset metric | Value |
|---|---:|
| Transaction records | 51,290 |
| Unique orders | 25,728 |
| Unique customers | 17,415 |
| Return records | 1,079 |
| Analysis period | 2012–2015 |

The original Global Superstore 2016 workbook is not included in this repository. It is excluded because redistribution permissions have not been established. The cleaned datasets and SQLite database generated during the analysis are included in `data/`.

To reproduce the analysis, obtain the Global Superstore 2016 dataset separately and place the original Excel workbook at:

`data/raw/global_superstore_2016.xlsx`

The data preparation scripts expect the workbook at this location.

*Note: The dataset does not specify a currency, so monetary values are presented without assigning a currency.*

## Project Structure

```text
Business-Operations-Analytics/
│
├── data/
│   ├── processed/
│   │   ├── orders_clean.csv
│   │   ├── people_clean.csv
│   │   └── returns_clean.csv
│   └── business_operations.db
│
├── powerbi/
│   └── Business_Operations_Strategic_Analysis.pbix
│
├── python/
│   ├── 01_data_understanding.py
│   ├── 02_data_quality.py
│   ├── 03_business_validation.py
│   ├── 04_data_cleaning.py
│   ├── 05_create_database.py
│   ├── 06_run_financial_analysis.py
│   └── 07_advanced_analysis.py
│
├── reports/
│   ├── figures/
│   ├── tables/
│   ├── initial_business_findings.md
│   └── business_recommendations.md
│
├── sql/
├── .gitignore
├── README.md
└── requirements.txt


``

```

## How to Run

1. Clone or download the repository.
2. Open the project directory in VS Code.
3. Set up a Python virtual environment and install the libraries required by the analysis scripts.
4. Run the Python scripts in numerical order from the project root.
5. Execute the SQL files against the generated SQLite database.
6. Open `powerbi/Business_Operations_Strategic_Analysis.pbix` in Power BI Desktop to explore the dashboard.

Example commands from the project root:

```bash
python python/01_data_understanding.py
python python/02_data_quality.py
python python/03_business_validation.py
python python/04_data_cleaning.py
python python/05_create_database.py
python python/06_run_financial_analysis.py
python python/07_advanced_analysis.py
```

## Project Outcome

This project demonstrates an end-to-end business analytics workflow, combining data preparation, database development, financial and operational analysis, customer segmentation, dashboard development, and strategic recommendation writing.

The objective is to translate raw business data into structured insights that can support better operational and management decisions.




