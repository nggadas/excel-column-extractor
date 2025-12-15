"""A python script for extracting certain columns from an excel file"""

from pathlib import Path

import pandas as pd


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent

EXCEL_DOCS_PATH = BASE_DIR.joinpath('exceldocs')
EXTRACTED_DOCS_PATH = EXCEL_DOCS_PATH.joinpath('extracted')

# Define the path to your Excel file (replace example.xlsx with filename)
EXCEL_FILE_PATH = EXCEL_DOCS_PATH.joinpath('example.xlsx')

# Define the output CSV file name (replace example.csv with filename)
CSV_FILE_PATH = EXTRACTED_DOCS_PATH.joinpath('example.csv')

# Define the columns you want to extract (case-sensitive!)
# e.g. ['column1', 'column2']
columns_to_extract = []

try:
    # 1. Read the Excel file, selecting only the specified columns
    df = pd.read_excel(EXCEL_FILE_PATH, usecols=columns_to_extract)

    # 2. Save the extracted DataFrame to a CSV file
    # index=False prevents pandas from writing the row index numbers as a column
    df.to_csv(CSV_FILE_PATH, index=False, encoding='utf-8')

    print(
        f"✅ Successfully extracted {len(df)} rows and saved to {CSV_FILE_PATH}")

except FileNotFoundError:
    print(f"❌ Error: Excel file not found at {EXCEL_FILE_PATH}")
except ValueError as e:
    print(
        f"❌ Error: Could not find all specified columns. Check column names (case-sensitive). Details: {e}")
except Exception as e:  # pylint: disable=W0718
    print(f"❌ An unexpected error occurred: {e}")
