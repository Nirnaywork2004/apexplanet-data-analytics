"""Setup and validation utility for the Superstore Sales dataset.

Usage:
    python scripts/setup_dataset.py             # Validate local dataset in data/
    python scripts/setup_dataset.py --download  # Attempt to download sample CSV into data/
"""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DEFAULT_FILENAME = "superstore_sales.csv"

# Common filenames produced when downloading Superstore Sales from Kaggle / Tableau.
KNOWN_FILENAMES = (
    "superstore_sales.csv",
    "Sample - Superstore.csv",
    "Superstore.csv",
    "train.csv",
)

EXPECTED_COLUMNS = {
    "Order ID",
    "Order Date",
    "Ship Date",
    "Customer ID",
    "Segment",
    "Country",
    "City",
    "State",
    "Region",
    "Product ID",
    "Category",
    "Sub-Category",
    "Product Name",
    "Sales",
    "Quantity",
    "Discount",
    "Profit",
}

# Public mirror URL for the classic Sample - Superstore CSV (optional convenience).
SAMPLE_URL = (
    "https://raw.githubusercontent.com/leonism/sample-superstore/master/data/superstore.csv"
)


def find_dataset() -> Path | None:
    """Return the path to an existing Superstore CSV in data/, if present."""
    for name in KNOWN_FILENAMES:
        candidate = DATA_DIR / name
        if candidate.is_file():
            return candidate
    csv_files = sorted(DATA_DIR.glob("*.csv"))
    return csv_files[0] if csv_files else None


def download_dataset(destination: Path, url: str = SAMPLE_URL) -> bool:
    """Attempt to download the Superstore Sales CSV to destination."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Attempting download from:\n  {url}")
    try:
        urllib.request.urlretrieve(url, destination)
    except (urllib.error.URLError, OSError) as exc:
        print(f"Download failed: {exc}")
        return False
    print(f"Saved dataset to: {destination}")
    return True


def print_manual_instructions() -> None:
    """Print clear steps for manually placing the dataset."""
    print(
        "\nManual dataset setup instructions:\n"
        "  1. Download the Superstore Sales dataset (CSV), e.g. from Kaggle:\n"
        "     https://www.kaggle.com/datasets/vivek468/superstore-dataset-final\n"
        f"  2. Place the CSV file inside:\n     {DATA_DIR}\n"
        f"  3. Optionally rename it to '{DEFAULT_FILENAME}'.\n"
        "  4. Re-run validation:\n"
        "     python scripts/setup_dataset.py\n"
    )


def validate_dataset(csv_path: Path) -> int:
    """Load the CSV and report shape, encoding, missing values, and schema check."""
    try:
        import pandas as pd
    except ImportError:
        print("Error: pandas is not installed. Run: pip install -r requirements.txt")
        return 1

    encodings = ("utf-8", "utf-8-sig", "cp1252", "latin1")
    df = None
    used_encoding = None
    for enc in encodings:
        try:
            df = pd.read_csv(csv_path, encoding=enc)
            used_encoding = enc
            break
        except UnicodeDecodeError:
            continue

    if df is None:
        print(f"Error: Could not decode '{csv_path}' with encodings {encodings}.")
        return 1

    print(f"Dataset found: {csv_path}")
    print(f"Encoding used: {used_encoding}")
    print(f"Shape: {df.shape[0]:,} rows x {df.shape[1]} columns")
    print(f"Duplicate rows: {df.duplicated().sum():,}")

    missing = df.isna().sum()
    missing_cols = missing[missing > 0]
    if missing_cols.empty:
        print("Missing values: None")
    else:
        print("Missing values by column:")
        for col, count in missing_cols.items():
            print(f"  - {col}: {count:,}")

    present_cols = {c.strip() for c in df.columns}
    missing_expected = sorted(EXPECTED_COLUMNS - present_cols)
    if missing_expected:
        print("\nNote: Some expected Superstore columns were not found:")
        for col in missing_expected:
            print(f"  - {col}")
    else:
        print("\nSchema check: All 17 expected Superstore columns are present.")

    print("\nColumns:")
    print(", ".join(df.columns.astype(str)))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Download or validate the Superstore Sales dataset in data/."
    )
    parser.add_argument(
        "--download",
        action="store_true",
        help="Attempt to download a sample Superstore CSV if not already present.",
    )
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = find_dataset()

    if csv_path is None and args.download:
        target = DATA_DIR / DEFAULT_FILENAME
        if download_dataset(target):
            csv_path = target

    if csv_path is None:
        print(f"No CSV dataset found in: {DATA_DIR}")
        print_manual_instructions()
        return 0

    return validate_dataset(csv_path)


if __name__ == "__main__":
    sys.exit(main())
