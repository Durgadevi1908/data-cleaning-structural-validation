"""
Task 1: Data Cleaning & Structural Validation
Run: python data_cleaning.py
Input : raw_data.csv
Output: cleaned_data.csv and validation_report.txt
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "raw_data.csv"
OUTPUT_FILE = BASE_DIR / "cleaned_data.csv"
REPORT_FILE = BASE_DIR / "validation_report.txt"

REQUIRED_COLUMNS = [
    "customer_id", "name", "email", "age",
    "city", "join_date", "purchase_amount"
]

def clean_data(data: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    report = []
    original_rows = len(data)

    # 1. Check required columns
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in data.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    data = data[REQUIRED_COLUMNS].copy()

    # 2. Remove extra spaces and standardize text
    for col in ["customer_id", "name", "email", "city"]:
        data[col] = data[col].astype("string").str.strip()

    data["email"] = data["email"].str.lower()
    data["city"] = data["city"].str.title()
    data["name"] = data["name"].str.title()

    # 3. Convert invalid numeric values to missing values
    data["age"] = pd.to_numeric(data["age"], errors="coerce")
    data["purchase_amount"] = pd.to_numeric(
        data["purchase_amount"], errors="coerce"
    )

    # 4. Convert dates into a consistent YYYY-MM-DD format
    data["join_date"] = pd.to_datetime(
        data["join_date"], errors="coerce", dayfirst=True
    )

    # 5. Remove duplicate records
    before_duplicates = len(data)
    data = data.drop_duplicates()
    duplicates_removed = before_duplicates - len(data)

    # 6. Handle missing values
    data["name"] = data["name"].fillna("Unknown")
    data["email"] = data["email"].replace("", pd.NA).fillna("Not Provided")
    data["city"] = data["city"].replace("", pd.NA).fillna("Unknown")

    if data["age"].notna().any():
        data["age"] = data["age"].fillna(data["age"].median())
    else:
        data["age"] = data["age"].fillna(0)

    if data["purchase_amount"].notna().any():
        data["purchase_amount"] = data["purchase_amount"].fillna(
            data["purchase_amount"].median()
        )
    else:
        data["purchase_amount"] = data["purchase_amount"].fillna(0)

    data["join_date"] = data["join_date"].dt.strftime("%Y-%m-%d").fillna("Unknown")

    # 7. Structural validation
    valid_id = data["customer_id"].notna() & (data["customer_id"] != "")
    valid_name = data["name"].notna() & (data["name"] != "")
    valid_age = data["age"].between(0, 100)
    valid_amount = data["purchase_amount"] >= 0

    invalid_rows = ~(valid_id & valid_name & valid_age & valid_amount)
    invalid_count = int(invalid_rows.sum())

    report.extend([
        f"Original row count: {original_rows}",
        f"Duplicate rows removed: {duplicates_removed}",
        f"Rows after cleaning: {len(data)}",
        f"Rows failing validation: {invalid_count}",
        f"Missing values after cleaning: {int(data.isna().sum().sum())}",
        "Required-column check: PASSED",
        "Text standardization: COMPLETED",
        "Numeric/date conversion: COMPLETED",
    ])

    # Keep only records that pass the basic validation rules
    data = data.loc[~invalid_rows].copy()
    return data, report


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "raw_data.csv was not found. Keep it in the same folder as this script."
        )

    raw_data = pd.read_csv(INPUT_FILE)
    cleaned_data, report = clean_data(raw_data)

    cleaned_data.to_csv(OUTPUT_FILE, index=False)
    REPORT_FILE.write_text("\n".join(report), encoding="utf-8")

    print("DATA CLEANING COMPLETED")
    print(f"Cleaned file saved: {OUTPUT_FILE.name}")
    print(f"Validation report saved: {REPORT_FILE.name}")
    print("\n".join(report))


if __name__ == "__main__":
    main()
