# Excel Column Extractor

This is a Python script that extracts specific columns from an Excel file and saves the extracted data into a CSV file. The project uses **`uv`** for managing dependencies and running the application.

### Features

* Extract specific columns from an Excel file (columns are case-sensitive).
* Save the extracted data as a CSV file.
* Handle common errors like file not found or incorrect column names.
* Automatically create necessary folders if they do not exist.

---

## Prerequisites

Before you start, ensure that you have the following installed:

* **Python 3.x**: Make sure Python is installed on your system.
* **`uv`**: This project uses the `uv` command for managing dependencies and running the application.

You can install `uv` using pip:

```bash
pip install uv
```

---

## Installation

### Step 1: Clone the Repository

Clone the repository or download the Python script to your local machine:

```bash
git clone https://github.com/nggadas/excel-column-extractor.git
cd excel-column-extractor
```

## Running the Project

### Option 1: Running with `uv` (Recommended)

1. **Sync the Project** (if not already done):

   ```bash
   uv sync
   ```

   This ensures that all required packages are installed, as specified in the `uv.lock` file.

2. **Run the Application**: Start the application by running:

   ```bash
   uv run main.py
   ```

### Option 2: Running Directly with Python

If you prefer to run the script directly without using `uv`, follow these steps:

#### Step 1: Activate the Virtual Environment

1. **For Windows**:
   If you're using `venv` or another virtual environment manager, activate your virtual environment using the following command:

   ```bash
   .\venv\Scripts\activate
   ```

   If you named your virtual environment something other than `venv`, replace `venv` with the actual name of your environment.

2. **For macOS/Linux**:
   On macOS or Linux, activate the virtual environment with:

   ```bash
   source venv/bin/activate
   ```

   Again, if your virtual environment has a different name, replace `venv` with your environment's name.

#### Step 2: Install Dependencies (if not done already)

Once the virtual environment is activated, install the required dependencies by running:

```bash
pip install openpyxl pandas
```

#### Step 3: Run the Script

With the virtual environment activated and dependencies installed, you can run the Python script:

```bash
python main.py
```

---

## How to Customize the Script

The script allows you to define:

1. **Path to your Excel file**.
2. **Output path for the CSV file**.
3. **Columns you want to extract** (case-sensitive).

### Define the Path to Your Excel File

The Excel file is read from the `exceldocs` folder. You can specify the exact file name and path here:

```python
EXCEL_FILE_PATH = EXCEL_DOCS_PATH.joinpath('example.xlsx')
```

**Instructions:**

* Replace `'example.xlsx'` with the name of your Excel file. Make sure the file is placed in the `exceldocs` folder.
* Example:

  ```python
  EXCEL_FILE_PATH = EXCEL_DOCS_PATH.joinpath('data.xlsx')
  ```

### Define the Output CSV File Name

The extracted data will be saved as a CSV file in the `extracted` folder. You can specify the output file name here:

```python
CSV_FILE_PATH = EXTRACTED_DOCS_PATH.joinpath('example.csv')
```

**Instructions:**

* Replace `'example.csv'` with your desired output CSV file name.
* Example:

  ```python
  CSV_FILE_PATH = EXTRACTED_DOCS_PATH.joinpath('extracted_data.csv')
  ```

### Define the Columns You Want to Extract

Specify the exact columns you want to extract from your Excel file. The column names are **case-sensitive**.

```python
columns_to_extract = ['Column1', 'Column2', 'Column3']
```

**Instructions:**

* Replace `['Column1', 'Column2', 'Column3']` with the actual columns from your Excel file that you want to extract.
* Example:

  ```python
  columns_to_extract = ['Name', 'Email', 'Phone']
  ```
* Ensure that the column names exactly match those in the Excel file, including capitalization.

---

## How the Script Works

1. **Reads the Excel file** (`example.xlsx`) from the `exceldocs` folder.
2. **Extracts the specified columns** from the Excel file.
3. **Saves the extracted data as a CSV** (`example.csv`) in the `extracted` folder.

### Example Run:

```bash
✅ Successfully extracted 100 rows and saved to extracted/example.csv
```

---

## Error Handling

The script includes basic error handling:

* **File Not Found**: If the Excel file is not found in the `exceldocs` folder, the script will print:

  ```bash
  ❌ Error: Excel file not found at exceldocs/example.xlsx
  ```

* **Invalid Columns**: If the specified columns are not found in the Excel file, you will see an error message indicating the issue:

  ```bash
  ❌ Error: Could not find all specified columns. Check column names (case-sensitive). Details: ...
  ```

* **Unexpected Errors**: If an unexpected error occurs, the script will print a generic error message:

  ```bash
  ❌ An unexpected error occurred: [error details]
  ```

---

### Installed Packages:

The project requires the following dependencies:

* **pandas** (>=2.3.3): Data manipulation library.
* **openpyxl** (>=3.1.5): Required for reading `.xlsx` files with pandas.
