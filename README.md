# ApexPlanet Data Analytics

## Objective

Set up a reproducible Python data analytics environment, prepare and clean the dataset, and perform exploratory data analysis (EDA) to uncover actionable business insights.

## Project Structure

```text
apexplanet-data-analytics/
├── data/               # Raw and cleaned datasets (CSV/DB files ignored by Git)
├── notebooks/          # Jupyter notebooks for EDA, visualization, and modeling
├── scripts/            # Reusable Python scripts (data setup, validation, ETL)
├── reports/            # Generated summaries, charts, and exported reports
├── dashboards/         # Dashboard files (e.g., Power BI, Tableau, or Plotly HTML)
├── requirements.txt    # Python package dependencies
├── .gitignore          # Files and directories excluded from version control
└── README.md           # Project overview and setup instructions
```

## Chosen Dataset: Superstore Sales

This project uses the **Superstore Sales** dataset (default choice; easily swappable for Telco Churn or E-commerce Sales).

- **Domain:** Retail sales, orders, shipping, customers, and product profitability
- **Typical size:** ~9,994 rows × 21 columns
- **Key fields:** `Order ID`, `Order Date`, `Ship Date`, `Ship Mode`, `Customer ID`, `Segment`, `Country`, `City`, `State`, `Region`, `Product ID`, `Category`, `Sub-Category`, `Product Name`, `Sales`, `Quantity`, `Discount`, `Profit`
- **Analytical questions:** Sales/profit trends over time, top/bottom-performing categories and regions, discount impact on profit, and customer segment behavior.

### Getting the Dataset

1. Download the Superstore Sales CSV (for example, [Superstore Dataset Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)).
2. Place the CSV file inside `data/` (optionally named `superstore_sales.csv`).
3. Validate the dataset using:
   ```powershell
   python scripts/setup_dataset.py
   ```
   You can also try downloading a sample copy directly with:
   ```powershell
   python scripts/setup_dataset.py --download
   ```

## Setup Instructions

### 1. Prerequisites

- Python 3.10+ (tested on Python 3.13)
- Git

### 2. Activate the Virtual Environment

From inside `apexplanet-data-analytics/`:

**Windows (PowerShell):**
```powershell
# Create only if .venv does not already exist
python -m venv .venv

# Activate
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Installed core libraries: `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`, `sqlalchemy`, and `jupyter`.

### 4. Launch Jupyter Notebook

```powershell
jupyter notebook
```

This opens Jupyter in your browser where you can create and run notebooks inside `notebooks/`.

## Git & GitHub Workflow

After creating an empty repository on GitHub, connect it and push your initial commit:

```powershell
git remote add origin https://github.com/<your-username>/<your-repo>.git
git branch -M main
git push -u origin main
```
