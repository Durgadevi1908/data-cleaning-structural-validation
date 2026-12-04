# Data Cleaning & Structural Validation

## Task 1

This project converts a raw customer dataset into a clean and consistent format.

### Objectives
- Remove duplicate records.
- Handle missing values.
- Standardize text values.
- Convert numeric and date columns into consistent formats.
- Validate the dataset structure and basic values.
- Save the cleaned dataset and a validation report.

## Project files

- `raw_data.csv` — sample input dataset containing duplicates, missing values, and inconsistent formats.
- `data_cleaning.py` — Python program used to clean and validate the data.
- `cleaned_data.csv` — generated output file (created after running the program).
- `validation_report.txt` — generated summary of cleaning and validation (created after running the program).

## Requirements

- Python 3.9 or later
- pandas

## Run the project

1. Install the required package:

   ```bash
   pip install pandas
   ```

2. Run the Python file:

   ```bash
   python data_cleaning.py
   ```

3. Check `cleaned_data.csv` and `validation_report.txt` in the same folder.

## Cleaning process

1. Check that all required columns are present.
2. Remove leading and trailing spaces.
3. Convert email addresses to lowercase and city/name values to title case.
4. Convert invalid numeric values into missing values.
5. Convert dates into `YYYY-MM-DD` format.
6. Remove exact duplicate rows.
7. Fill missing text and numeric values.
8. Validate customer ID, name, age, and purchase amount.
9. Export the cleaned data and validation report.

## Note

The included customer records are sample data created for demonstrating the cleaning process. Replace `raw_data.csv` with an authorized dataset if your task requires a specific dataset.
