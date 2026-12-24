# ApexPlanet Data Analytics

## Objective

Set up a reproducible Python data analytics environment, clean the Superstore Sales dataset, and perform exploratory data analysis (EDA) to uncover actionable business insights.

## Project Structure

```text
apexplanet-data-analytics/
├── data/
│   ├── superstore_sales.csv     # Raw downloaded dataset (ignored by Git)
│   └── cleaned_dataset.csv      # Cleaned dataset (tracked by Git)
├── notebooks/
│   └── 01_data_cleaning_and_eda.ipynb  # Full Day 3–6 cleaning + EDA notebook
├── scripts/
│   └── setup_dataset.py         # Dataset download & validation utility
├── reports/                     # Saved high-resolution EDA charts (PNG)
├── dashboards/                  # Dashboard files (future phases)
├── requirements.txt             # Python package dependencies
├── .gitignore                   # Excludes venv, caches, raw CSVs; keeps cleaned_dataset.csv
└── README.md                    # Project overview, cleaning summary & insights
```

## Chosen Dataset: Superstore Sales

- **Domain:** Retail sales, orders, shipping, customers, and product profitability (2015–2018)
- **Raw size:** `10,800 rows × 21 columns` (9,994 Orders rows + appended `People` and `Returns` sheets)
- **Cleaned size:** `9,993 rows × 26 columns` (`5,009` unique orders, `793` customers)
- **Key fields:** `Order ID`, `Order Date`, `Ship Date`, `Ship Mode`, `Customer ID`, `Segment`, `Country`, `City`, `State`, `Postal Code`, `Region`, `Product ID`, `Category`, `Sub-Category`, `Product Name`, `Sales`, `Quantity`, `Discount`, `Profit`, plus IQR-capped `*_Capped` columns and `Is_Outlier`.

## Data Cleaning Summary (Day 3–4)

Performed in [`notebooks/01_data_cleaning_and_eda.ipynb`](notebooks/01_data_cleaning_and_eda.ipynb):

- **Missing Values:** Removed `806` trailing non-order rows (`People` and `Returns` sheets concatenated in the source CSV) where `Order Date` was null. Imputed `11` missing `Postal Code` values — all **Burlington, Vermont** — with `05401`. Final nulls: **`0`**.
- **Duplicates:** Detected `504` exact full-row duplicates inside the appended raw `Returns` section and `1` duplicate order line inside the Orders table excluding surrogate `Row ID` (`US-2015-150119`, `FUR-CH-10002965`). Removed it to retain **`9,993` unique order lines**.
- **Data Types:** Parsed `Order Date` & `Ship Date` to `datetime` (`2015-01-03` to `2018-12-30`; `0` invalid date pairs), cast `Row ID`/`Quantity` to `int64`, formatted `Postal Code` as zero-padded 5-character strings, trimmed whitespace, and converted 7 categorical columns to `category`.
- **Outliers (IQR Method):** Detected outliers in `Sales` (1,167), `Profit` (1,881), `Quantity` (170), and `Discount` (856) — `2,851` unique rows (`28.53%`). Applied IQR capping into `*_Capped` columns (`0` outliers after capping) while preserving original values intact for accurate business totals.

## Key EDA Findings (Day 5–6)

Overall performance: **$2,296,919.49** sales | **$286,409.08** profit | **12.47%** margin.

1. **Discounts ≥30% destroy profit:** Orders with 0% discount generated **$320,987.60** profit (29.51% margin; 0% loss rate), whereas orders with ≥30% discount (`1,392` lines) lost **-$135,364.00** (96.8% unprofitable; 100% of >40% discounts lost money).
2. **Technology powers profit; Furniture trails on margin:** Technology delivers **50.79%** of total profit ($145,454.95; 17.40% margin). Furniture generates more revenue than Office Supplies ($741,718 vs. $719,047) but only **6.45%** of profit ($18,463.33; 2.49% margin).
3. **Three loss-making sub-categories:** Tables (-$17,725.48, -8.56% margin), Bookcases (-$3,472.56, -3.02% margin), and Supplies (-$1,189.10, -2.55% margin) erode **-$22,387.14** combined. Copiers ($55,617.82; 37.20% margin) leads profitability.
4. **Central lags on margin due to heavy discounting:** Central posts 28% more revenue than South ($501,240 vs. $391,722) yet earns less profit ($39,706 vs. $46,749; 7.92% margin), tied to its **24.04%** average discount vs. West's **10.93%**.
5. **Strong growth & Q4 seasonality:** Annual sales grew **+51.50%** (2015→2018) and profit rose **+88.55%**. Q4 (Oct–Dec) drives **38.23%** of total sales, led by November ($352,461) and December ($325,294).

### Generated Charts (`reports/`)

- `numeric_distributions_raw.png` — Histograms & boxplots of original numeric metrics
- `numeric_distributions_capped.png` — Histograms & boxplots after IQR capping
- `sales_profit_category_region.png` — Sales & profit by Category and Region
- `sales_profit_subcategory.png` — Sales & profit across all 17 Sub-Categories
- `discount_profit_impact.png` — Total profit & loss-making order rate by discount band
- `correlation_heatmap.png` — Pearson correlation heatmap of numeric features
- `sales_profit_trends.png` — Monthly sales & profit trends (2015–2018) with Q4 highlights

## Setup Instructions

```powershell
# 1. Enter project directory & activate virtual environment
cd apexplanet-data-analytics
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies (if setting up fresh)
pip install -r requirements.txt

# 3. Download/validate dataset
python scripts/setup_dataset.py --download

# 4. Launch Jupyter Notebook
jupyter notebook
```
